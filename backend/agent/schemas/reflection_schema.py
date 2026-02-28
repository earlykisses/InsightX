from pydantic import BaseModel
from typing import Optional


class ReflectionResult(BaseModel):
    status: str                # ok | retry | fail
    confidence: float
    reason: str
    suggested_tool: Optional[str] = None