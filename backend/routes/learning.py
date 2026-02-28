from fastapi import APIRouter
from agent.learning.learning_memory import get_learning_snapshot

router = APIRouter(prefix="/learning", tags=["learning"])


@router.get("/")
def learning_snapshot():
    return get_learning_snapshot()