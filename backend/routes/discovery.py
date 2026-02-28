from fastapi import APIRouter

from agent.discovery.discovery_engine import discover_insights
from services.data_summary import get_data_summary

router = APIRouter()


@router.get("/discover")
def discover():

    summary = get_data_summary()
    result = discover_insights(summary)

    return result.model_dump()