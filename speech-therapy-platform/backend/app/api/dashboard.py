from fastapi import APIRouter
from datetime import datetime
from app.db.mongo import db

router = APIRouter()

@router.get("/dashboard/{user_id}")
async def get_dashboard(user_id: str):

    now = datetime.utcnow()
    current_month = now.month
    current_year = now.year

    # ---- ALL USER SESSIONS ----
    sessions = await db.assessments.find(
        {"user_id": user_id}
    ).sort("created_at", 1).to_list(None)

    if not sessions:
        return {
            "current_overall": 0,
            "practice_days": 0,
            "total_sessions": 0,
            "skills": {
                "pronunciation": 0,
                "fluency": 0,
                "clarity": 0
            },
            "progress": []
        }

    # ---- CURRENT OVERALL (LATEST SESSION) ----
    latest = sessions[-1]
    current_overall = latest["overall"]

    # ---- FILTER THIS MONTH ----
    monthly_sessions = [
        s for s in sessions
        if s["created_at"].month == current_month
        and s["created_at"].year == current_year
    ]

    # ---- PRACTICE STREAK (DISTINCT DAYS) ----
    practice_days = len({
        s["created_at"].date() for s in monthly_sessions
    })

    # ---- TOTAL SESSIONS THIS MONTH ----
    total_sessions = len(monthly_sessions)

    # ---- SKILL AVERAGES ----
    pronunciation_avg = sum(s["pronunciation"] for s in sessions) / len(sessions)
    fluency_avg = sum(s["fluency"] for s in sessions) / len(sessions)
    clarity_avg = sum(s["clarity"] for s in sessions) / len(sessions)

    # ---- PROGRESS (SESSION-TO-SESSION) ----
    progress = [{"overall": s["overall"]} for s in sessions]

    return {
        "current_overall": round(current_overall),
        "practice_days": practice_days,
        "total_sessions": total_sessions,
        "skills": {
            "pronunciation": round(pronunciation_avg),
            "fluency": round(fluency_avg),
            "clarity": round(clarity_avg)
        },
        "progress": progress
    }
