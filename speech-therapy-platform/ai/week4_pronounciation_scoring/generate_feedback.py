import json
import os

def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    phoneme_scores_path = os.path.join(BASE_DIR, "phoneme_scores.json")
    word_scores_path = os.path.join(BASE_DIR, "word_scores.json")
    output_path = os.path.join(BASE_DIR, "feedback.json")

    with open(phoneme_scores_path, "r", encoding="utf-8") as f:
        phoneme_data = json.load(f)

    with open(word_scores_path, "r", encoding="utf-8") as f:
        word_data = json.load(f)

    feedback = []

    for p_item, w_item in zip(phoneme_data, word_data):
        weak_phonemes = set()
        incorrect_phonemes = set()

        for ph in p_item["phoneme_analysis"]:
            if ph.get("label") == "weak":
                weak_phonemes.add(ph["phoneme"])
            elif ph.get("label") == "incorrect":
                incorrect_phonemes.add(ph["phoneme"])

        weak_words = []
        incorrect_words = []

        for w in w_item["word_scores"]:
            if w["label"] == "weak":
                weak_words.append(w["word"])
            elif w["label"] == "incorrect":
                incorrect_words.append(w["word"])

        feedback.append({
            "audio_file": p_item["audio_file"],
            "overall_score": p_item["average_pronunciation_score"],

            "weak_phonemes": list(weak_phonemes),
            "incorrect_phonemes": list(incorrect_phonemes),

            "weak_words": weak_words,
            "incorrect_words": incorrect_words,

            "summary": generate_summary(
                weak_phonemes,
                incorrect_phonemes,
                weak_words,
                incorrect_words
            )
        })

        print(f"🗣 Feedback generated for {p_item['audio_file']}")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(feedback, f, indent=2)

    print("\n🎉 Phoneme + Word feedback generation completed!")

def generate_summary(weak_ph, incorrect_ph, weak_w, incorrect_w):
    messages = []

    if incorrect_w:
        messages.append(
            f"Pronunciation errors in words: {', '.join(incorrect_w)}."
        )
    if weak_w:
        messages.append(
            f"Words needing improvement: {', '.join(weak_w)}."
        )
    if weak_ph or incorrect_ph:
        messages.append(
            f"Focus on sounds: {', '.join(set(weak_ph | incorrect_ph))}."
        )

    if not messages:
        return "Excellent pronunciation! Keep it up."

    return " ".join(messages)

if __name__ == "__main__":
    main()
