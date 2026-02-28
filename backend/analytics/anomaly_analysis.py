from services.data_service import load_data
from analytics.time_analysis import apply_filters, detect_time_column


def compute_series(df, time_col, metric):
    grouped = df.groupby(time_col)

    if metric == "failure_rate":
        return grouped.apply(
            lambda x: (x["transaction_status"] == "FAILED").mean() * 100
        )

    if metric == "average_amount":
        return grouped["amount"].mean()

    if metric == "volume":
        return grouped.size()

    return None


def detect_spikes(series):
    if series is None or series.empty:
        return None

    threshold = series.mean() + series.std()

    spikes = series[series > threshold]

    return threshold, spikes


def failure_spikes(entities=None, metric="failure_rate"):
    df = load_data()

    time_col = detect_time_column(df)
    if time_col is None:
        return None

    df = apply_filters(df, entities, exclude=time_col)

    if df.empty:
        return None

    series = compute_series(df, time_col, metric)
    if series is None:
        return None

    threshold, spikes = detect_spikes(series)
    if spikes is None:
        return None

    return {
        "metric": f"{metric}_spikes",
        "time_dimension": time_col,
        "threshold": round(threshold, 3),
        "spikes": spikes.round(3).to_dict()
    }