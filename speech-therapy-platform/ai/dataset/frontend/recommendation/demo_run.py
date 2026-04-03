from weakness_mapper import map_weaknesses
from recommender import recommend_sentences

scores = {
    "r": 0.62,
    "th": 0.45,
    "s": 0.82
}

weak_phonemes = map_weaknesses(scores)
recommendations = recommend_sentences(weak_phonemes)

print("Weak phonemes:", weak_phonemes)
print("Recommended practice sentences:")

for phoneme, sentences in recommendations.items():
    print(f"{phoneme}:")
    for s in sentences:
        print(" -", s)