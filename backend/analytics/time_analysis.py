from services.data_service import load_data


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


def detect_time_column(df):
    # priority order
    preferred = [
        "hour_of_day",
        "day_of_week",
        "date",
        "timestamp"
    ]

    for col in preferred:
        if col in df.columns:
            return col

    # fallback: first datetime column
    datetime_cols = df.select_dtypes(include=["datetime64"]).columns
    if len(datetime_cols) > 0:
        return datetime_cols[0]

    return None


def compute_time_metric(grouped, metric):
    if metric == "volume":
        return grouped.size()

    if metric == "failure_rate":
        return grouped.apply(
            lambda x: (x["transaction_status"] == "FAILED").mean() * 100
        )

    if metric == "average_amount":
        return grouped["amount"].mean()

    return None


def hourly_volume(entities: dict, metric="volume"):
    df = load_data()

    time_col = detect_time_column(df)

    if time_col is None:
        return None

    df = apply_filters(df, entities, exclude=time_col)

    if df.empty:
        return None

    grouped = df.groupby(time_col)

    result = compute_time_metric(grouped, metric)

    if result is None:
        return None

    return {
        "metric": metric,
        "time_dimension": time_col,
        "values": result.round(2).to_dict()
    }