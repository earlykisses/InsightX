from services.data_service import load_data


def normalize(text):
    return str(text).lower().replace("_", " ").strip()


def value_match(value_norm: str, msg: str, msg_words):
    # exact phrase match
    if value_norm in msg:
        return True

    # word level match (safe)
    parts = value_norm.split()
    if all(p in msg_words for p in parts):
        return True

    return False


def extract_entities(message: str):
    df = load_data()

    msg = normalize(message)
    msg_words = set(msg.split())

    entities = {}

    # ---------- categorical detection ----------
    categorical_cols = df.select_dtypes(include="object").columns

    for col in categorical_cols:
        values = df[col].dropna().unique()

        matches = []

        for v in values:
            v_norm = normalize(v)

            if value_match(v_norm, msg, msg_words):
                matches.append(v)

        if matches:
            entities[col] = matches if len(matches) > 1 else matches[0]

    # ---------- boolean detection (weekend etc) ----------
    bool_cols = df.select_dtypes(include="bool").columns

    for col in bool_cols:
        if col.replace("_", " ") in msg:
            if "not" in msg or "weekday" in msg:
                entities[col] = False
            else:
                entities[col] = True

    return entities