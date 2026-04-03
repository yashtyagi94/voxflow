from fastapi import APIRouter
from app.ai.recommendation_engine import generate_recommendations_llm
from app.ai.utils import normalize_recommendations

router = APIRouter()

@router.post("/recommendations")
async def generate_recommendations(payload: dict):
    weak_phonemes = payload.get("weak_phonemes", [])
    word_scores = payload.get("word_scores", {})
    overall_score = payload.get("overall_score", 0)

    try:
        raw_data = generate_recommendations_llm(
            weak_phonemes, word_scores, overall_score
        )
        data = normalize_recommendations(raw_data)
    except Exception as e:
        return {
            "error": "LLM response parsing failed",
            "details": str(e)
        }

    return {
        "recommendations": data,
        "meta": {
            "weak_phonemes": weak_phonemes,
            "overall_score": overall_score
        }
    }
