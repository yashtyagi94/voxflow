from fastapi import APIRouter
from app.core.database import db

router = APIRouter(prefix="/progress", tags=["Progress"])

@router.get("/summary/{user_id}")
async def progress_summary(user_id: str):
    cursor = db.assessments.find({
        "user_id": user_id.strip(),
        "scores": {"$exists": True}
    })

    total = 0
    total_score = 0
    phoneme_frequency = {}

    async for doc in cursor:
        scores = doc.get("scores", {})
        overall = scores.get("overall_score")

        if overall is None:
            continue

        total += 1
        total_score += overall

        for ph in scores.get("weak_phonemes", []):
            phoneme_frequency[ph] = phoneme_frequency.get(ph, 0) + 1

    if total == 0:
        return {"message": "No valid assessments yet"}

    return {
        "user_id": user_id,
        "total_attempts": total,
        "average_score": round(total_score / total, 2),
        "most_problematic_phonemes": sorted(
            phoneme_frequency.items(),
            key=lambda x: x[1],
            reverse=True
        )[:5]
    }


@router.get("/history/{user_id}")
async def assessment_history(user_id: str, limit: int = 10):
    cursor = (
        db.assessments
        .find({
            "user_id": user_id.strip(),
            "scores": {"$exists": True}
        })
        .sort("created_at", -1)
        .limit(limit)
    )

    history = []
    async for doc in cursor:
        scores = doc.get("scores", {})

        history.append({
            "assessment_id": str(doc["_id"]),
            "sentence": doc.get("sentence", ""),
            "overall_score": scores.get("overall_score", 0),
            "weak_phonemes": scores.get("weak_phonemes", []),
            "created_at": doc.get("created_at")
        })

    return {
        "user_id": user_id,
        "count": len(history),
        "history": history
    }
    
from datetime import datetime, timedelta


@router.get("/streak/{user_id}")
async def daily_streak(user_id: str):
    cursor = (
        db.assessments
        .find({"user_id": user_id.strip()})
        .sort("created_at", -1)
    )

    dates = set()
    async for doc in cursor:
        dates.add(doc["created_at"].date())

    if not dates:
        return {"streak": 0}

    streak = 0
    today = datetime.utcnow().date()

    while today in dates:
        streak += 1
        today -= timedelta(days=1)

    return {
        "streak": streak
    }

