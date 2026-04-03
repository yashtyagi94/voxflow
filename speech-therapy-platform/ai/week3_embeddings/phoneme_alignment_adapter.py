import json
import os

# --------------------------------------------------
# Helper: find file anywhere in project
# --------------------------------------------------
def find_file(root_dir, filename):
    for root, _, files in os.walk(root_dir):
        if filename in files:
            return os.path.join(root, filename)
    return None


# --------------------------------------------------
# Parse phoneme string (Week 1 output)
# --------------------------------------------------
def parse_phoneme_string(phoneme_str):
    """
    Converts space-separated phoneme string into phoneme tokens.
    Example:
    "DH S N SH" -> ["DH", "S", "N", "SH"]
    """
    if not phoneme_str:
        return []

    return phoneme_str.strip().split()



# --------------------------------------------------
# Generate pseudo phoneme timestamps
# --------------------------------------------------
def generate_pseudo_alignment(phonemes, total_duration):
    if not phonemes or total_duration <= 0:
        return []

    per_phoneme = total_duration / len(phonemes)
    alignment = []

    current_time = 0.0
    for p in phonemes:
        alignment.append({
            "phoneme": p,
            "start": round(current_time, 3),
            "end": round(current_time + per_phoneme, 3)
        })
        current_time += per_phoneme

    return alignment


# --------------------------------------------------
# Main
# --------------------------------------------------
def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))

    # 🔍 Auto-detect required files
    phoneme_map_path = find_file(PROJECT_ROOT, "phoneme_map.json")
    sentence_meta_path = find_file(PROJECT_ROOT, "audio_text_alignment.json")

    if not phoneme_map_path:
        raise FileNotFoundError("❌ phoneme_map.json not found anywhere in project")

    if not sentence_meta_path:
        raise FileNotFoundError("❌ audio_text_alignment.json not found anywhere in project")

    print(f"✅ Found phoneme map at: {phoneme_map_path}")
    print(f"✅ Found sentence metadata at: {sentence_meta_path}")

    with open(phoneme_map_path, "r", encoding="utf-8") as f:
        phoneme_map = json.load(f)

    with open(sentence_meta_path, "r", encoding="utf-8") as f:
        sentence_meta = json.load(f)

    final_output = []

    for entry in sentence_meta:
        audio_file = entry.get("audio_file")
        duration = entry.get("duration_seconds", 0)

        if not audio_file or duration <= 0:
            continue

        sentence_id = audio_file.replace(".wav", "")

        if sentence_id not in phoneme_map:
            print(f"⚠️  Skipping {sentence_id}: phonemes not found")
            continue

        phoneme_str = phoneme_map[sentence_id]["phonemes"]
        phoneme_list = parse_phoneme_string(phoneme_str)

        alignment = generate_pseudo_alignment(phoneme_list, duration)

        final_output.append({
            "audio_file": audio_file,
            "alignment": alignment
        })

    output_path = os.path.join(BASE_DIR, "phoneme_alignment.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(final_output, f, indent=2)

    print("🎉 Week 3 pseudo phoneme alignment generated successfully!")
    print(f"📄 Output saved at: {output_path}")


if __name__ == "__main__":
    main()
