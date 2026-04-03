def map_weaknesses(scores):
    """
    scores example:
    {
        "r": 0.62,
        "th": 0.45,
        "s": 0.80
    }
    """
    weak_phonemes = []

    for phoneme, score in scores.items():
        if score < 0.7:
            weak_phonemes.append(phoneme)

    return weak_phonemes