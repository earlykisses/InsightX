from typing import Dict, Any

# core agents
from agent.planner.planner import generate_plan
from agent.executor.executor import execute_plan
from agent.reflection.reflector import reflect_on_result
from agent.clarification.clarifier import generate_clarification

# optional agents
from agent.discovery.discovery_engine import run_discovery
from agent.alerts.alert_engine import generate_alerts
from agent.storytelling.storyteller import generate_story

from agent.tools import run_tool, TOOL_REGISTRY


def coordinate_request(
    question: str,
    intent: Dict[str, Any],
    entities: Dict[str, Any],
    session_context: Dict[str, Any] | None = None
):
    """
    Central orchestration layer.
    Decides which agents run.
    """

    session_context = session_context or {}

    # =========================================================
    # 1️⃣ Planner
    # =========================================================
    plan = generate_plan(
        question=question,
        intent=intent,
        entities=entities,
        tool_registry=TOOL_REGISTRY
    )

    # =========================================================
    # ⭐ Clarification strategy
    # =========================================================
    if plan and getattr(plan, "strategy", None) == "clarify":

        clarification = generate_clarification(
            question,
            intent,
            entities,
            TOOL_REGISTRY
        )

        return {
            "plan": plan,
            "analytics": None,
            "reflection": None,
            "alerts": None,
            "discovery": None,
            "story": None,
            "clarification": clarification
        }

    # =========================================================
    # 2️⃣ Execute analytics
    # =========================================================
    analytics_result = execute_plan(
        plan,
        TOOL_REGISTRY,
        context={
            "intent": intent,
            "entities": entities
        }
    )

    # fallback safety
    if analytics_result is None:
        analytics_result = run_tool(intent, entities)

    # =========================================================
    # 3️⃣ Reflection
    # =========================================================
    reflection = reflect_on_result(
        question,
        intent,
        entities,
        analytics_result,
        TOOL_REGISTRY
    )

    reflection_dict = (
        reflection.model_dump()
        if hasattr(reflection, "model_dump")
        else reflection
    )

    # retry if needed
    if reflection_dict and reflection_dict.get("status") == "retry":
        analytics_result = run_tool(intent, entities)

    # =========================================================
    # ⭐ 4️⃣ Autonomous discovery (background intelligence)
    # =========================================================
    discovery = run_discovery()

    # =========================================================
    # ⭐ 5️⃣ Alerts
    # =========================================================
    alerts = generate_alerts()

    # =========================================================
    # ⭐ 6️⃣ Storytelling (session aware)
    # =========================================================
    story = None

    if session_context:
        story = generate_story(session_context)

    return {
        "plan": plan,
        "analytics": analytics_result,
        "reflection": reflection_dict,
        "alerts": alerts,
        "discovery": discovery,
        "story": story,
        "clarification": None
    }