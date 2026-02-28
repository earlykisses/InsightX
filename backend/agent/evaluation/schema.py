from pydantic import BaseModel


class EvaluationResult(BaseModel):
    relevance: float
    reasoning_quality: float
    insight_quality: float
    correctness: float
    overall: float
    summary: str