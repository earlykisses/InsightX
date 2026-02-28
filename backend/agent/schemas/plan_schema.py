from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional


class PlanStep(BaseModel):
    id: str
    tool: str
    purpose: str
    params: Dict[str, Any] = Field(default_factory=dict)
    depends_on: List[str] = Field(default_factory=list)


class ExecutionPlan(BaseModel):
    strategy: str = "single"     # single | multi | clarify | retry
    confidence: float = 0.5
    reasoning: Optional[str] = None
    steps: List[PlanStep] = Field(default_factory=list)