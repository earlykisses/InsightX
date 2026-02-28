import json
from services.gemini_service import ask_gemini
from agent.storytelling.story_schema import StoryResult
from agent.cache.runtime_cache import STORY_CACHE


def _safe_parse(text: str):
    try:
        text = text.replace("```json", "").replace("```", "").strip()
        data = json.loads(text)
        return StoryResult(**data)
    except Exception:
        return None


def generate_story(session_context: dict):

    key = str(session_context)

    # ⭐ CACHE
    if key in STORY_CACHE:
        return STORY_CACHE[key]

    prompt = f"""
You are a leadership analytics storyteller.

Session context:
{session_context}

Create an executive narrative.

Return JSON:
{{
 "summary": "...",
 "key_themes": [],
 "risks": [],
 "opportunities": [],
 "recommended_focus": []
}}
"""

    raw = ask_gemini(prompt)

    parsed = _safe_parse(raw)

    result = parsed if parsed else StoryResult(
        summary="No story generated",
        key_themes=[],
        risks=[],
        opportunities=[],
        recommended_focus=[]
    )

    # ⭐ SAVE CACHE
    STORY_CACHE[key] = result

    return result