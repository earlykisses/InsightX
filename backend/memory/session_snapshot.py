from memory.context_store import get_context


def build_session_snapshot(
    last_insight: dict | None = None,
    last_alerts: dict | None = None,
    last_discovery: dict | None = None
):
    """
    Global session state for storytelling + multi-agent reasoning
    """

    ctx = get_context() or {}

    return {
        "intent": ctx.get("intent"),
        "entities": ctx.get("entities"),
        "last_insight": last_insight,
        "alerts": last_alerts,
        "discovery": last_discovery
    }