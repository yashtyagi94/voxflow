import json

def recommend_sentences(weak_phonemes):
    with open("sentence_bank.json", "r") as f:
        sentence_bank = json.load(f)

    recommendations = {}

    for phoneme in weak_phonemes:
        recommendations[phoneme] = sentence_bank.get(phoneme, [])

    return recommendations