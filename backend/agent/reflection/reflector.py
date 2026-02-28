import json
from agent.schemas.reflection_schema import ReflectionResult
from services.gemini_service import ask_gemini


def _safe_parse(text: str):
    try:
        text = text.replace("```json", "").replace("```", "").strip()
        data = json.loads(text)
        return ReflectionResult(**data)
    except Exception:
        return None


def reflect_on_result(question, intent, entities, analytics_result, tool_registry=None):

    # ---------- fast rule guard ----------
    if analytics_result is None:
        return ReflectionResult(
            status="retry",
            confidence=0.2,
            reason="No analytics result"
        )

    prompt = f"""
You are an AI reflection agent.

User question:
{question}

Intent:
{intent}

Entities:
{entities}

Analytics result:
{analytics_result}

Evaluate:

1. Did this answer the question?
2. Is tool correct?
3. Is result missing info?

Return JSON:

{{
 "status": "ok | retry | fail",
 "confidence": 0-1,
 "reason": "...",
 "suggested_tool": "optional"
}}
"""

    try:
        raw = ask_gemini(prompt)
        parsed = _safe_parse(raw)

        if parsed:
            return parsed

    except Exception:
        pass

    # ---------- fallback ----------
    return ReflectionResult(
        status="ok",
        confidence=0.6,
        reason="Fallback reflection"
    )