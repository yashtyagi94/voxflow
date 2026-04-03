import json
from g2p_en import G2p
g2p = G2p()


def extract_phonemes(sentence):
    phonemes = g2p(sentence)
    phonemes = [p for p in phonemes if p.isalpha()]
    return " ".join(phonemes)


def main():
    # Read sentences
    with open("../sentences/sentences.txt", "r", encoding="utf-8") as f:
        sentences = f.readlines()

    phoneme_data = {}

    for idx, sentence in enumerate(sentences):
        sentence = sentence.strip()
        if sentence:
            phoneme_data[f"sentence_{idx+1}"] = {
                "text": sentence,
                "phonemes": extract_phonemes(sentence)
            }

    # Save phoneme mapping
    with open("../phonemes/phoneme_map.json", "w", encoding="utf-8") as f:
        json.dump(phoneme_data, f, indent=2)

    print("Week 1 Part 2 completed: Phoneme map generated.")

if __name__ == "__main__":
    main()
