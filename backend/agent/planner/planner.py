import json
from agent.schemas.plan_schema import ExecutionPlan
from agent.planner.prompt import build_planner_prompt
from services.gemini_service import ask_gemini


def _safe_parse(text: str):
    if not text:
        return None

    try:
        cleaned = text.replace("```json", "").replace("```", "").strip()
        data = json.loads(cleaned)
        return ExecutionPlan(**data)
    except Exception:
        return None


def _fallback_plan(intent, entities, tool_registry):
    tool = intent.get("metric") or intent.get("intent")

    if tool not in tool_registry:
        return None

    return ExecutionPlan(
        strategy="single",
        confidence=0.4,
        reasoning="fallback planner",
        steps=[
            {
                "id": "step1",
                "tool": tool,
                "purpose": "fallback execution",
                "params": entities,
                "depends_on": []
            }
        ]
    )


def generate_plan(question, intent, entities, tool_registry):

    tools = list(tool_registry.keys())

    prompt = f"""
You are an advanced analytics planner.

User question:
{question}

Intent:
{intent}

Entities:
{entities}

Available tools:
{tools}

Decide strategy first:
- single step
- multi step
- clarification needed
- retry

Return JSON:

{{
 "strategy": "...",
 "confidence": 0-1,
 "reasoning": "...",
 "steps": [...]
}}
"""

    raw = ask_gemini(prompt)

    plan = _safe_parse(raw)

    if plan:
        return plan

    return _fallback_plan(intent, entities, tool_registry)