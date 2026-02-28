from pydantic import BaseModel
from typing import List


class StoryResult(BaseModel):
    summary: str
    key_themes: List[str]
    risks: List[str]
    opportunities: List[str]
    recommended_focus: List[str]