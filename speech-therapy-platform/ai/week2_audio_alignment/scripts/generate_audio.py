import os
from gtts import gTTS

# Path to sentence file
SENTENCE_FILE = "ai/week1_phoneme_data/sentences/sentences.txt"

# Output directory
OUTPUT_DIR = "ai/week2_audio_alignment/outputs/audio"

# Create output folder if it does not exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Read sentences
with open(SENTENCE_FILE, "r", encoding="utf-8") as f:
    sentences = f.readlines()

# Generate audio files
for idx, sentence in enumerate(sentences):
    sentence = sentence.strip()
    if sentence:
        tts = gTTS(text=sentence, lang="en")
        output_path = os.path.join(OUTPUT_DIR, f"sentence_{idx+1}.wav")
        tts.save(output_path)
        print(f"Generated: {output_path}")

print("Week 2 Part 1 completed: Audio generation finished.")
