import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "..", "assets")

SENTENCE_MAP_PATH = os.path.join(
    ASSETS_DIR,
    "sentence_audio_map.json"
)

PHONEME_ALIGNMENT_PATH = os.path.join(
    ASSETS_DIR,
    "phoneme_alignment.json"
)

def normalize(text: str) -> str:
    return text.strip().lower()

def load_alignment_for_sentence(sentence: str):
    sentence = normalize(sentence)

    # Load sentence → audio map
    with open(SENTENCE_MAP_PATH, "r", encoding="utf-8") as f:
        sentence_map = json.load(f)

    if sentence not in sentence_map:
        return None

    audio_file = sentence_map[sentence]["audio_file"]

    # Load phoneme alignments
    with open(PHONEME_ALIGNMENT_PATH, "r", encoding="utf-8") as f:
        alignments = json.load(f)

    for item in alignments:
        if item.get("audio_file") == audio_file:
            return item["alignment"]

    return None
