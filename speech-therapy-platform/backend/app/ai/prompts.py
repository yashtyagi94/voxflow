def recommendation_prompt(
    weak_phonemes: list,
    word_scores: dict,
    overall_score: float,
    level: str = "beginner"
):
    return f"""
User pronunciation analysis:

Weak phonemes: {", ".join(weak_phonemes)}
Word scores: {word_scores}
Overall score: {overall_score}%
User level: {level}

Tasks:
1. Explain pronunciation mistakes simply
2. Give 2 tips per weak phoneme
3. Generate 5 short practice sentences focusing on weak phonemes
4. Keep tone friendly and motivating

Return STRICT JSON with keys:
- explanation
- phoneme_tips
- practice_sentences
"""
