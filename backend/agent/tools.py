from analytics.failure_analysis import failure_rate
from analytics.amount_analysis import average_amount
from analytics.comparison_analysis import compare_metric
from analytics.time_analysis import hourly_volume
from analytics.anomaly_analysis import failure_spikes

from nlp.comparison_router import detect_comparison_dimension
from agent.tool_selector import llm_select_tool


# ---------- TOOL REGISTRY ----------
TOOL_REGISTRY = {
    "failure_rate": lambda intent, entities: failure_rate(entities),
    "average_amount": lambda intent, entities: average_amount(entities),
    "time_series": lambda intent, entities: hourly_volume(entities),
    "anomaly": lambda intent, entities: failure_spikes(entities),
    "comparison": lambda intent, entities: compare_metric(
        metric=intent.get("metric", "failure_rate"),
        group_by=detect_comparison_dimension(entities),
        entities=entities
    )
}


def execute_tool(tool_name, intent, entities):
    tool = TOOL_REGISTRY.get(tool_name)
    if not tool:
        return None

    try:
        return tool(intent, entities)
    except Exception:
        return None


def run_tool(intent, entities):
    metric = intent.get("metric")
    intent_type = intent.get("intent")

    # ---------- PRIMARY ----------
    if metric in TOOL_REGISTRY:
        result = execute_tool(metric, intent, entities)
        if result:
            return result

    if intent_type in TOOL_REGISTRY:
        result = execute_tool(intent_type, intent, entities)
        if result:
            return result

    # ---------- AUTO METRIC FALLBACK ----------
    if intent_type == "analysis":
        for candidate in ["failure_rate", "average_amount"]:
            result = execute_tool(candidate, intent, entities)
            if result:
                return result

    # ---------- LLM FALLBACK ----------
    selected = llm_select_tool(str(intent))
    if selected:
        result = execute_tool(selected, intent, entities)
        if result:
            return result

    # ---------- FINAL SAFE FALLBACK ----------
    try:
        return failure_rate(entities)
    except Exception:
        return None