from fastapi import APIRouter

from agent.alerts.alert_engine import generate_alerts
from services.data_summary import get_data_summary

router = APIRouter()


@router.get("/alerts")
def alerts():

    summary = get_data_summary()
    result = generate_alerts(summary)

    return result.model_dump()