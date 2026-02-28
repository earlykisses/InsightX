from apscheduler.schedulers.background import BackgroundScheduler

from services.data_summary import get_data_summary
from agent.discovery.discovery_engine import discover_insights
from agent.alerts.alert_engine import generate_alerts

scheduler = BackgroundScheduler()


def run_autonomous_cycle():
    """
    Autonomous intelligence cycle.
    Runs discovery + alerts periodically.
    """

    try:
        summary = get_data_summary()

        # warm caches
        discover_insights(summary)
        generate_alerts(summary)

        print("✅ Autonomous cycle executed")

    except Exception as e:
        print("Scheduler error:", e)


def start_scheduler():
    """
    Start background scheduler once.
    """

    scheduler.add_job(
        run_autonomous_cycle,
        "interval",
        minutes=5,  # ⭐ change later if needed
        id="autonomous_cycle",
        replace_existing=True
    )

    scheduler.start()