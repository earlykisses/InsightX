import json
from time import time
from services.gemini_service import ask_gemini
from agent.alerts.alert_schema import AlertResult
from agent.cache.runtime_cache import ALERTS_CACHE, is_valid


def _safe_parse(text: str):
    try:
        text = text.replace("```json", "").replace("```", "").strip()
        data = json.loads(text)
        return AlertResult(**data)
    except Exception:
        return None


def generate_alerts(df_summary: dict):

    # ⭐ CACHE
    if ALERTS_CACHE["data"] and is_valid(ALERTS_CACHE["ts"]):
        return ALERTS_CACHE["data"]

    prompt = f"""
You are an analytics alert agent.

Dataset summary:
{df_summary}

Detect ONLY important alerts:

- anomalies
- risks
- spikes
- major trend shifts

Return JSON:
{{
 "alerts": [
   {{
     "title": "...",
     "description": "...",
     "severity": "medium | high",
     "metric": "..."
   }}
 ]
}}
"""

    raw = ask_gemini(prompt)

    parsed = _safe_parse(raw)
    result = parsed if parsed else AlertResult(alerts=[])

    # ⭐ SAVE CACHE
    ALERTS_CACHE["data"] = result
    ALERTS_CACHE["ts"] = time()

    return result