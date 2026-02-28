from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional


class PlanStep(BaseModel):
    id: str
    tool: str
    purpose: str
    inputs: Dict[str, Any] = Field(default_factory=dict)
    depends_on: List[str] = Field(default_factory=list)


class ExecutionPlan(BaseModel):
    steps: List[PlanStep] = Field(default_factory=list)
    reasoning: Optional[str] = None