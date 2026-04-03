from app.ai.groq_client import call_groq
from app.ai.prompts import recommendation_prompt
from app.ai.utils import extract_json_from_llm

def generate_recommendations_llm(
    weak_phonemes: list,
    word_scores: dict,
    overall_score: int
) -> dict:
    prompt = recommendation_prompt(
        weak_phonemes=weak_phonemes,
        word_scores=word_scores,
        overall_score=overall_score
    )

    raw_response = call_groq(prompt)
    return extract_json_from_llm(raw_response)
