from services.data_service import load_data

def average_amount(entities: dict):
    df = load_data()

    filtered = df.copy()

    if "transaction_type" in entities:
        filtered = filtered[
            filtered["transaction_type"] == entities["transaction_type"]
        ]

    if "merchant_category" in entities:
        filtered = filtered[
            filtered["merchant_category"] == entities["merchant_category"]
        ]

    if "is_weekend" in entities:
        filtered = filtered[
            filtered["is_weekend"] == entities["is_weekend"]
        ]

    if len(filtered) == 0:
        return {"average_amount": None, "count": 0}

    avg = filtered["amount"].mean()

    return {
        "average_amount": round(avg, 2),
        "count": len(filtered)
    }
