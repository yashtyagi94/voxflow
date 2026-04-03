from pathlib import Path
import json

def load_reference_embeddings():
    base_dir = Path(__file__).resolve().parents[1]  # points to app/
    ref_path = base_dir / "assets" / "reference_phoneme_embeddings.json"

    with open(ref_path, "r", encoding="utf-8") as f:
        return json.load(f)
