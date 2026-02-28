from pydantic import BaseModel
from typing import List


class InsightItem(BaseModel):
    title: str
    description: str
    severity: str   # low | medium | high


class DiscoveryResult(BaseModel):
    insights: List[InsightItem]