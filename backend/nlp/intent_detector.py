def detect_intent(message: str):
    text = message.lower()

    intent = "analysis"
    metric = None

    # -------- intent detection (generic) --------

    comparison_keywords = ["compare", "vs", "versus", "difference"]
    time_keywords = ["trend", "over time", "by hour", "by day", "peak"]
    anomaly_keywords = ["anomaly", "unusual", "spike", "abnormal", "outlier"]

    if any(k in text for k in comparison_keywords):
        intent = "comparison"

    elif any(k in text for k in time_keywords):
        intent = "time_series"

    elif any(k in text for k in anomaly_keywords):
        intent = "anomaly"

    # -------- metric inference (global) --------

    metric_keywords = {
        "failure_rate": ["fail", "failure", "error", "decline"],
        "average_amount": ["average", "avg", "mean", "typical"],
        "volume": ["volume", "count", "transactions", "activity"]
    }

    for m, words in metric_keywords.items():
        if any(w in text for w in words):
            metric = m
            break

    # default metric logic
    if metric is None:
        if intent == "comparison":
            metric = "failure_rate"
        elif intent == "time_series":
            metric = "volume"
        elif intent == "anomaly":
            metric = "failure_spikes"
        else:
            metric = "failure_rate"

    return {
        "intent": intent,
        "metric": metric
    }