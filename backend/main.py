from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# ---------- Routes ----------
from routes.chat import router as chat_router
from routes.discovery import router as discovery_router
from routes.alerts import router as alerts_router
from routes.story import router as story_router

# ---------- Services ----------
from services.data_service import load_data

# ---------- Scheduler ⭐ ----------
from agent.scheduler.background_scheduler import start_scheduler


app = FastAPI(title="InsightX Hybrid Analytics Agent")


# =========================================================
# CORS (hackathon friendly)
# =========================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================================================
# Startup — preload dataset + start scheduler ⭐
# =========================================================
@app.on_event("startup")
def startup():
    load_data()          # preload dataset
    start_scheduler()    # start autonomous intelligence


# =========================================================
# Routes
# =========================================================
app.include_router(chat_router)        # conversational analytics
app.include_router(discovery_router)   # autonomous discovery
app.include_router(alerts_router)      # proactive alerts
app.include_router(story_router)       # executive storytelling


# =========================================================
# Health check
# =========================================================
@app.get("/")
def root():
    return {
        "status": "ok",
        "service": "InsightX Hybrid Agent",
        "features": [
            "chat",
            "planner",
            "executor",
            "reflection",
            "clarification",
            "evaluation",
            "multi-agent orchestration",
            "autonomous discovery",
            "proactive alerts",
            "storytelling",
            "scheduler"
        ]
    }