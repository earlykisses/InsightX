from services.gemini_service import ask_gemini
from agent.cache.runtime_cache import INSIGHT_CACHE


def generate_empty_insight(question, intent, entities):
    return {
        "status": "no_data",
        "message": "No analytics result available for this query.",
        "question": question,
        "intent": intent,
        "entities": entities
    }


def generate_insight(question, analytics_result, intent, entities):

    # ⭐ CACHE
    if question in INSIGHT_CACHE:
        return INSIGHT_CACHE[question]

    if not analytics_result:
        return generate_empty_insight(question, intent, entities)

    prompt = f"""
You are an executive analytics assistant.

User question:
{question}

Intent:
{intent}

Entities:
{entities}

Analytics result:
{analytics_result}

Return JSON with:
- key_insight
- supporting_data
- explanation
- suggested_action

Short. Clear.
"""

    try:
        response = ask_gemini(prompt)

        if not response:
            return generate_empty_insight(question, intent, entities)

        # ⭐ SAVE CACHE
        INSIGHT_CACHE[question] = response

        return response

    except Exception:
        return generate_empty_insight(question, intent, entities)