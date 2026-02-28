import json
from time import time
from services.gemini_service import ask_gemini
from agent.discovery.discovery_schema import DiscoveryResult
from agent.cache.runtime_cache import DISCOVERY_CACHE, is_valid


def _safe_parse(text: str):
    try:
        text = text.replace("```json", "").replace("```", "").strip()
        data = json.loads(text)
        return DiscoveryResult(**data)
    except Exception:
        return None


def discover_insights(df_summary: dict):
    """
    Autonomous discovery with caching.
    """

    # ⭐ CACHE
    if DISCOVERY_CACHE["data"] and is_valid(DISCOVERY_CACHE["ts"]):
        return DISCOVERY_CACHE["data"]

    prompt = f"""
You are an autonomous analytics agent.

Dataset summary:
{df_summary}

Detect important insights:

- anomalies
- trends
- risks
- opportunities

Return JSON:
{{
 "insights": [
   {{
     "title": "...",
     "description": "...",
     "severity": "low | medium | high"
   }}
 ]
}}
"""

    raw = ask_gemini(prompt)

    parsed = _safe_parse(raw)
    result = parsed if parsed else DiscoveryResult(insights=[])

    # ⭐ SAVE CACHE
    DISCOVERY_CACHE["data"] = result
    DISCOVERY_CACHE["ts"] = time()

    return result