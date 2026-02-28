from services.data_service import load_data

def failure_rate(entities: dict):
    df = load_data()

    filtered = df.copy()

    if "transaction_type" in entities:
        filtered = filtered[
            filtered["transaction_type"] == entities["transaction_type"]
        ]

    if "is_weekend" in entities:
        filtered = filtered[
            filtered["is_weekend"] == entities["is_weekend"]
        ]

    if len(filtered) == 0:
        return {"failure_rate": None, "count": 0}

    total = len(filtered)
    failed = (filtered["transaction_status"] == "FAILED").sum()

    rate = (failed / total) * 100

    return {
        "failure_rate": round(rate, 2),
        "count": total
    }
