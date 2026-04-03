from app.ai.scoring import score_pronunciation
from app.ai.word_scoring import score_words
from app.ai.recommendation_engine import generate_recommendations_llm

def run_ai_pipeline(audio_path: str, sentence: str) -> dict:
    """
    Full AI pipeline:
    1. Phoneme scoring
    2. Word scoring
    3. Weak phoneme detection
    4. LLM recommendations (only if needed)
    """

    scoring_result = score_pronunciation(
        audio_path=audio_path,
        sentence=sentence
    )

    phoneme_scores = scoring_result["phoneme_scores"]
    weak_phonemes = scoring_result["weak_phonemes"]

    # Word-level scoring
    word_scores = score_words(sentence, phoneme_scores)

    recommendations = {}
    if weak_phonemes:
        recommendations = generate_recommendations_llm(
            weak_phonemes=weak_phonemes,
            word_scores=word_scores,
            overall_score=scoring_result["overall_score"]
        )

    return {
        "overall_score": scoring_result["overall_score"],
        "fluency": scoring_result["fluency"],
        "phoneme_scores": phoneme_scores,
        "word_scores": word_scores,
        "weak_phonemes": weak_phonemes,
        "recommendations": recommendations
    }
