from services.gemini_service import ask_gemini


def generate_explanation(question, intent, plan, reflection, evaluation):
    """
    Explain agent reasoning for judges.
    """

    plan_dict = plan.model_dump() if hasattr(plan, "model_dump") else plan
    reflection_dict = (
        reflection.model_dump() if hasattr(reflection, "model_dump") else reflection
    )
    evaluation_dict = (
        evaluation.model_dump() if hasattr(evaluation, "model_dump") else evaluation
    )

    prompt = f"""
You are explaining an AI system's reasoning.

User question:
{question}

Intent:
{intent}

Plan:
{plan_dict}

Reflection:
{reflection_dict}

Evaluation:
{evaluation_dict}

Explain:

- why tool was chosen
- reasoning path
- confidence
- alternative approaches not chosen

Return JSON:
{{
 "decision_summary": "...",
 "tool_reason": "...",
 "confidence_explanation": "...",
 "alternatives_considered": []
}}
"""

    try:
        raw = ask_gemini(prompt)
        return raw
    except Exception:
        return {
            "decision_summary": "Explanation unavailable",
            "tool_reason": "",
            "confidence_explanation": "",
            "alternatives_considered": []
        }