import json
import os

# --------------------------------------------------
# Paths
# --------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# assets -> app -> backend -> project root
PROJECT_ROOT = os.path.abspath(
    os.path.join(BASE_DIR, "..", "..", "..")
)

INPUT_PATH = os.path.join(
    PROJECT_ROOT,
    "ai",
    "week2_audio_alignment",
    "outputs",
    "alignment",
    "audio_text_alignment.json"
)

OUTPUT_PATH = os.path.join(
    BASE_DIR,
    "sentence_audio_map.json"
)

# --------------------------------------------------
def normalize_sentence(text: str) -> str:
    return text.strip().lower()

def main():
    print("🔍 Looking for:", INPUT_PATH)

    if not os.path.exists(INPUT_PATH):
        raise FileNotFoundError(f"❌ Missing input file: {INPUT_PATH}")

    with open(INPUT_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    sentence_map = {}

    for item in data:
        sentence = item.get("sentence")
        audio_file = item.get("audio_file")
        duration = item.get("duration_seconds")

        if not sentence or not audio_file:
            continue

        key = normalize_sentence(sentence)

        sentence_map[key] = {
            "audio_file": audio_file,
            "duration": duration
        }

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(sentence_map, f, indent=2)

    print("✅ sentence_audio_map.json generated")
    print(f"📄 Saved at: {OUTPUT_PATH}")
    print(f"🧠 Total sentences mapped: {len(sentence_map)}")

if __name__ == "__main__":
    main()
