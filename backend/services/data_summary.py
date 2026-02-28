from functools import lru_cache
from services.data_service import load_data


@lru_cache(maxsize=1)
def get_data_summary():
    df = load_data()

    return {
        "rows": len(df),
        "columns": list(df.columns),
        "numeric_stats": df.describe().to_dict(),
        "top_categories": {
            c: df[c].value_counts().head(5).to_dict()
            for c in df.select_dtypes(include="object").columns[:5]
        }
    }