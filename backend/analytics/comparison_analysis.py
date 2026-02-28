from services.data_service import load_data


# ---------- metric registry (global design) ----------
METRIC_REGISTRY = {
    "failure_rate": {
        "type": "rate",
        "column": "transaction_status",
        "positive_value": "FAILED"
    },
    "average_amount": {
        "type": "mean",
        "column": "amount"
    },
    "volume": {
        "type": "count"
    }
}


def apply_filters(df, entities, exclude=None):
    if not entities:
        return df

    for col, val in entities.items():
        if col == exclude:
            continue

        if col not in df.columns:
            continue

        if isinstance(val, list):
            df = df[df[col].isin(val)]
        else:
            df = df[df[col] == val]

    return df


def compute_group_metric(grouped, metric):
    spec = METRIC_REGISTRY.get(metric)

    if not spec:
        return None

    if spec["type"] == "rate":
        col = spec["column"]
        pos = spec["positive_value"]

        return grouped.apply(lambda x: (x[col] == pos).mean() * 100)

    if spec["type"] == "mean":
        return grouped[spec["column"]].mean()

    if spec["type"] == "count":
        return grouped.size()

    return None


def compare_metric(metric: str, group_by: str, entities=None):
    df = load_data()

    if group_by not in df.columns:
        return None

    df = apply_filters(df, entities, exclude=group_by)

    if df.empty:
        return None

    grouped = df.groupby(group_by)

    result = compute_group_metric(grouped, metric)

    if result is None:
        return None

    return {
        "metric": metric,
        "group_by": group_by,
        "values": result.round(2).to_dict()
    }