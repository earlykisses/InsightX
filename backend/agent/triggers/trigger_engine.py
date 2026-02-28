from agent.triggers.trigger_rules import detect_trigger_signals

from agent.discovery.discovery_engine import discover_insights
from agent.alerts.alert_engine import generate_alerts
from agent.storytelling.storyteller import generate_story


def run_triggers(
    analytics_result,
    reflection,
    session_context,
    data_summary=None
):
    """
    Executes proactive behaviors based on signals.
    """

    signals = detect_trigger_signals(
        analytics_result,
        reflection,
        session_context
    )

    outputs = {
        "trigger_signals": signals,
        "trigger_alerts": None,
        "trigger_discovery": None,
        "trigger_story": None
    }

    # ---------- alerts ----------
    if signals["alert"] and data_summary:
        outputs["trigger_alerts"] = generate_alerts(data_summary)

    # ---------- discovery ----------
    if signals["discovery"] and data_summary:
        outputs["trigger_discovery"] = discover_insights(data_summary)

    # ---------- storytelling ----------
    if signals["story"]:
        outputs["trigger_story"] = generate_story(session_context)

    return outputs