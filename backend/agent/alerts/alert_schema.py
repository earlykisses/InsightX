from pydantic import BaseModel
from typing import List


class AlertItem(BaseModel):
    title: str
    description: str
    severity: str
    metric: str


class AlertResult(BaseModel):
    alerts: List[AlertItem]