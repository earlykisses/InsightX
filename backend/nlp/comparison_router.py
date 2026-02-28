from services.data_service import load_data


def detect_comparison_dimension(entities: dict):
    # ---------- primary rule: list entity ----------
    for k, v in entities.items():
        if isinstance(v, list):
            return k

    # ---------- secondary rule: first categorical entity ----------
    if entities:
        return next(iter(entities.keys()))

    # ---------- schema-aware fallback ----------
    df = load_data()

    # pick first categorical column dynamically
    categorical_cols = df.select_dtypes(include="object").columns

    if len(categorical_cols) > 0:
        return categorical_cols[0]

    # last fallback → first column of dataset
    return df.columns[0]