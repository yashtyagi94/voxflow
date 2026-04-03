import json
import os
from collections import defaultdict

def classify(score):
    if score >= 0.85:
        return "correct"
    elif score >= 0.65:
        return "weak"
    else:
        return "incorrect"

def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))

    phoneme_scores_path = os.path.join(
        BASE_DIR, "phoneme_scores.json"
    )

    alignment_path = os.path.join(
        PROJECT_ROOT,
        "ai",
        "week2_audio_alignment",
        "outputs",
        "alignment",
        "audio_text_alignment.json"
    )

    output_path = os.path.join(BASE_DIR, "word_scores.json")

    with open(phoneme_scores_path, "r", encoding="utf-8") as f:
        phoneme_scores = json.load(f)

    with open(alignment_path, "r", encoding="utf-8") as f:
        alignments = json.load(f)

    results = []

    for item in phoneme_scores:
        audio_file = item["audio_file"]
        phonemes = item["phoneme_analysis"]

        # Find matching alignment
        alignment = next(
            a for a in alignments if a["audio_file"] == audio_file
        )

        words = alignment["sentence"].split()
        word_scores = []

        idx = 0
        for word in words:
            phoneme_count = max(1, len(word) // 2)
            chunk = phonemes[idx: idx + phoneme_count]
            idx += phoneme_count

            scores = [p["similarity"] for p in chunk if "similarity" in p]
            avg = round(sum(scores) / len(scores), 3) if scores else 0

            word_scores.append({
                "word": word,
                "score": avg,
                "label": classify(avg)
            })

        results.append({
            "audio_file": audio_file,
            "word_scores": word_scores
        })

        print(f"✅ Word scoring done for {audio_file}")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("\n🎉 Word-level scoring completed!")

if __name__ == "__main__":
    main()
