import json
from services.gemini_service import ask_gemini
from agent.evaluation.schema import EvaluationResult


def _safe_parse(text: str):
    try:
        text = text.replace("```json", "").replace("```", "").strip()
        data = json.loads(text)
        return EvaluationResult(**data)
    except Exception:
        return None


def evaluate_response(question, intent, analytics_result, insight):

    prompt = f"""
You are an evaluation agent.

User question:
{question}

Intent:
{intent}

Analytics result:
{analytics_result}

Insight:
{insight}

Score from 0 to 1:

- relevance
- reasoning_quality
- insight_quality
- correctness
- overall

Return JSON:
{{
 "relevance": 0.0,
 "reasoning_quality": 0.0,
 "insight_quality": 0.0,
 "correctness": 0.0,
 "overall": 0.0,
 "summary": "short evaluation"
}}
"""

    raw = ask_gemini(prompt)

    parsed = _safe_parse(raw)
    if parsed:
        return parsed

    return EvaluationResult(
        relevance=0.7,
        reasoning_quality=0.7,
        insight_quality=0.7,
        correctness=0.7,
        overall=0.7,
        summary="Fallback evaluation"
    )