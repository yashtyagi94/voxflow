def score_words(sentence: str, phoneme_scores: dict):
    """
    Aggregate phoneme scores into word-level scores
    """

    words = sentence.lower().split()
    phonemes = list(phoneme_scores.keys())

    word_scores = {}
    idx = 0

    for word in words:
        phoneme_count = max(1, len(word) // 2)
        chunk = phonemes[idx: idx + phoneme_count]
        idx += phoneme_count

        scores = [phoneme_scores[p] for p in chunk if p in phoneme_scores]
        sentence_avg = round(
            sum(phoneme_scores.values()) / len(phoneme_scores), 3
        )

        avg = round(sum(scores) / len(scores), 3) if scores else sentence_avg

        if avg >= 0.85:
            label = "correct"
        elif avg >= 0.65:
            label = "weak"
        else:
            label = "incorrect"

        word_scores[word] = {
            "score": avg,
            "label": label
        }

    return word_scores
