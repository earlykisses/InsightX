from fastapi import APIRouter
from pydantic import BaseModel

# ---------- NLP ----------
from nlp.intent_detector import detect_intent
from nlp.entity_extractor import extract_entities

# ---------- Memory ----------
from memory.context_store import update_context, get_context
from memory.session_snapshot import build_session_snapshot

# ---------- Tools ----------
from agent.tools import run_tool, TOOL_REGISTRY

# ---------- Multi-agent orchestrator ----------
from agent.orchestrator.orchestrator import run_multi_agent

# ---------- Clarification ----------
from agent.clarification.clarifier import generate_clarification

# ---------- Insight ----------
from agent.insight.insight_generator import generate_insight

# ---------- Triggers ----------
from agent.triggers.trigger_engine import run_triggers
from services.data_summary import get_data_summary

# ---------- Timeline ⭐ ----------
from agent.timeline.timeline_builder import build_timeline

# ⭐ Explanation layer (optional safe)
try:
    from agent.explanation.explainer import generate_explanation
except Exception:
    generate_explanation = None


router = APIRouter()


class ChatRequest(BaseModel):
    message: str


def _safe_dump(obj):
    if hasattr(obj, "model_dump"):
        return obj.model_dump()
    return obj


@router.post("/chat")
def chat(req: ChatRequest):

    # =========================================================
    # 1️⃣ NLP
    # =========================================================
    intent = detect_intent(req.message)
    entities = extract_entities(req.message)

    # =========================================================
    # 2️⃣ Memory merge
    # =========================================================
    previous = get_context() or {"entities": {}}
    merged_entities = {**previous.get("entities", {}), **entities}

    # =========================================================
    # 3️⃣ Multi-agent orchestration
    # =========================================================
    multi = run_multi_agent(
        req.message,
        intent,
        merged_entities,
        TOOL_REGISTRY
    ) or {}

    plan = multi.get("plan")
    analytics_result = multi.get("analytics")
    reflection = multi.get("reflection")
    evaluation = multi.get("evaluation")

    reflection_dict = _safe_dump(reflection)
    evaluation_dict = _safe_dump(evaluation)

    # =========================================================
    # ⭐ Clarification
    # =========================================================
    if plan and getattr(plan, "strategy", None) == "clarify":

        clarification_question = generate_clarification(
            req.message,
            intent,
            merged_entities,
            TOOL_REGISTRY
        )

        return {
            "intent": intent,
            "entities": merged_entities,
            "plan": _safe_dump(plan),
            "reflection": None,
            "analytics": None,
            "evaluation": None,
            "timeline": None,
            "triggers": None,
            "explanation": None,
            "response": {
                "key_insight": "Clarification needed",
                "explanation": getattr(plan, "reasoning", ""),
                "suggested_action": clarification_question
            }
        }

    # =========================================================
    # ⭐ Safety fallback
    # =========================================================
    if analytics_result is None:
        analytics_result = run_tool(intent, merged_entities)

    # =========================================================
    # ⭐ Reflection retry
    # =========================================================
    if reflection_dict and reflection_dict.get("status") == "retry":
        analytics_result = run_tool(intent, merged_entities)

    # =========================================================
    # 4️⃣ Memory update
    # =========================================================
    update_context(intent, merged_entities)

    # =========================================================
    # 5️⃣ Insight generation
    # =========================================================
    reply = generate_insight(
        req.message,
        analytics_result,
        intent,
        merged_entities
    )

    # =========================================================
    # ⭐ Explanation layer
    # =========================================================
    explanation = None
    if generate_explanation:
        try:
            explanation = generate_explanation(
                req.message,
                intent,
                plan,
                reflection,
                evaluation
            )
        except Exception:
            explanation = None

    # =========================================================
    # ⭐ Autonomous triggers
    # =========================================================
    session_snapshot = build_session_snapshot(last_insight=analytics_result)
    summary = get_data_summary()

    trigger_outputs = run_triggers(
        analytics_result,
        reflection_dict,
        session_snapshot,
        data_summary=summary
    ) or {}

    triggers_payload = {
        "signals": trigger_outputs.get("trigger_signals"),
        "alerts": _safe_dump(trigger_outputs.get("trigger_alerts")),
        "discovery": _safe_dump(trigger_outputs.get("trigger_discovery")),
        "story": _safe_dump(trigger_outputs.get("trigger_story")),
    }

    # =========================================================
    # ⭐ Timeline layer (reasoning trace)
    # =========================================================
    timeline = build_timeline(
        req.message,
        intent,
        plan,
        analytics_result,
        reflection,
        evaluation,
        triggers_payload
    )

    # =========================================================
    # 6️⃣ Final response
    # =========================================================
    return {
        "intent": intent,
        "entities": merged_entities,
        "plan": _safe_dump(plan),
        "reflection": reflection_dict,
        "analytics": analytics_result,
        "evaluation": evaluation_dict,
        "explanation": explanation,
        "timeline": timeline,
        "triggers": triggers_payload,
        "response": reply
    }