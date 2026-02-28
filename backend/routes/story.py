from fastapi import APIRouter

# ---------- Snapshot ----------
from memory.session_snapshot import build_session_snapshot

# ---------- Story Agent ----------
from agent.storytelling.storyteller import generate_story

router = APIRouter(prefix="/story", tags=["story"])


@router.get("/")
def story():

    # =========================================================
    # 1️⃣ Build session snapshot (global agent context)
    # =========================================================
    snapshot = build_session_snapshot()

    # =========================================================
    # 2️⃣ Generate executive story
    # =========================================================
    story_result = generate_story(snapshot)

    # =========================================================
    # 3️⃣ Return structured narrative
    # =========================================================
    return {
        "session_snapshot": snapshot,
        "story": story_result.model_dump()
        if hasattr(story_result, "model_dump")
        else story_result
    }