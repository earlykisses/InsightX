from time import time

DISCOVERY_CACHE = {
    "data": None,
    "ts": 0
}

ALERTS_CACHE = {
    "data": None,
    "ts": 0
}

INSIGHT_CACHE = {}
STORY_CACHE = {}

CACHE_TTL = 300  # 5 minutes


def is_valid(ts):
    return (time() - ts) < CACHE_TTL