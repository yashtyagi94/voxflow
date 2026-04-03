import json
import os
import numpy as np
from numpy.linalg import norm

# -------------------------------
# Cosine similarity
# -------------------------------
def cosine_similarity(a, b):
    return float(np.dot(a, b) / (norm(a) * norm(b)))

# -------------------------------
# Phoneme score category
# -------------------------------
def classify_score(score):
    if score >= 0.85:
        return "correct"
    elif score >= 0.65:
        return "weak"
    else:
        return "incorrect"

# -------------------------------
# Main
# -------------------------------
def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))

    user_embeddings_path = os.path.join(
        PROJECT_ROOT,
        "ai",
        "week3_embeddings",
        "phoneme_embeddings.json"
    )

    reference_embeddings_path = os.path.join(
        BASE_DIR,
        "reference_phoneme_embeddings.json"
    )

    output_path = os.path.join(BASE_DIR, "phoneme_scores.json")

    # -------------------------------
    # Load data
    # -------------------------------
    with open(user_embeddings_path, "r", encoding="utf-8") as f:
        user_data = json.load(f)

    with open(reference_embeddings_path, "r", encoding="utf-8") as f:
        reference_data = json.load(f)

    results = []

    # -------------------------------
    # Score phonemes
    # -------------------------------
    for item in user_data:
        audio_file = item["audio_file"]

        phoneme_results = []
        total_score = 0
        count = 0

        for ph in item["phoneme_embeddings"]:
            phoneme = ph["phoneme"]

            if phoneme not in reference_data:
                phoneme_results.append({
                    "phoneme": phoneme,
                    "status": "missing_reference"
                })
                continue

            user_vec = np.array(ph["embedding"])
            ref_vec = np.array(reference_data[phoneme])

            similarity = cosine_similarity(user_vec, ref_vec)
            label = classify_score(similarity)

            phoneme_results.append({
                "phoneme": phoneme,
                "similarity": round(similarity, 3),
                "label": label
            })

            total_score += similarity
            count += 1

        avg_score = round(total_score / count, 3) if count else 0

        results.append({
            "audio_file": audio_file,
            "average_pronunciation_score": avg_score,
            "phoneme_analysis": phoneme_results
        })

        print(f"✅ Scored {audio_file}")

    # -------------------------------
    # Save output
    # -------------------------------
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("\n🎉 Phoneme pronunciation scoring completed!")
    print(f"📁 Output saved to: {output_path}")

if __name__ == "__main__":
    main()
