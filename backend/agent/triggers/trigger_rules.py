def detect_trigger_signals(analytics_result, reflection, session_context):
    """
    Generic trigger detection.
    Returns signals describing what should happen next.
    """

    signals = {
        "alert": False,
        "discovery": False,
        "story": False,
        "deep_analysis": False
    }

    if not analytics_result:
        return signals

    # ---------- anomaly / failure spike ----------
    if isinstance(analytics_result, dict):
        if "failure_spikes" in str(analytics_result).lower():
            signals["alert"] = True

        if "anomaly" in str(analytics_result).lower():
            signals["alert"] = True
            signals["discovery"] = True

    # ---------- reflection low confidence ----------
    if reflection and reflection.get("confidence", 1) < 0.6:
        signals["deep_analysis"] = True

    # ---------- session maturity → storytelling ----------
    if session_context and session_context.get("entities"):
        signals["story"] = True

    return signals