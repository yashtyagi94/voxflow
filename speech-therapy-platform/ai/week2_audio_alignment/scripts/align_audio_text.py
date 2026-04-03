import os
import json
import librosa

AUDIO_DIR = "ai/week2_audio_alignment/outputs/audio"
SENTENCE_FILE = "ai/week1_phoneme_data/sentences/sentences.txt"
OUTPUT_DIR = "ai/week2_audio_alignment/outputs/alignment"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load sentences
with open(SENTENCE_FILE, "r", encoding="utf-8") as f:
    sentences = [line.strip() for line in f if line.strip()]

alignment_data = []

audio_files = sorted(os.listdir(AUDIO_DIR))

for idx, audio_file in enumerate(audio_files):
    audio_path = os.path.join(AUDIO_DIR, audio_file)

    try:
        y, sr = librosa.load(audio_path, sr=None)
        duration = round(librosa.get_duration(y=y, sr=sr), 2)
    except Exception as e:
        print(f"Error loading {audio_file}: {e}")
        continue

    entry = {
        "audio_file": audio_file,
        "sentence": sentences[idx] if idx < len(sentences) else "",
        "duration_seconds": duration
    }

    alignment_data.append(entry)

# Save output
output_path = os.path.join(OUTPUT_DIR, "audio_text_alignment.json")
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(alignment_data, f, indent=4)

print("Week 2 Part 2 completed: Audio–text alignment generated.")
print(f"Saved to: {output_path}")
