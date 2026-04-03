import json
import os
import librosa
import torch
import numpy as np
from transformers import Wav2Vec2Processor, Wav2Vec2Model

# --------------------------------------------------
# Load wav2vec2 (feature extractor only)
# --------------------------------------------------
processor = Wav2Vec2Processor.from_pretrained(
    "facebook/wav2vec2-base-960h"
)
model = Wav2Vec2Model.from_pretrained(
    "facebook/wav2vec2-base-960h"
)
model.eval()


# --------------------------------------------------
# Extract embedding for an audio segment
# --------------------------------------------------
def extract_embedding(audio_segment, sr):
    inputs = processor(
        audio_segment,
        sampling_rate=sr,
        return_tensors="pt",
        padding=True
    )

    with torch.no_grad():
        outputs = model(**inputs)

    # Mean pooling over time dimension
    embedding = outputs.last_hidden_state.mean(dim=1)
    return embedding.squeeze().numpy()


# --------------------------------------------------
# Main pipeline
# --------------------------------------------------
def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))

    # Paths
    alignment_path = os.path.join(BASE_DIR, "phoneme_alignment.json")
    audio_root = os.path.join(
        PROJECT_ROOT,
        "ai",
        "week2_audio_alignment",
        "outputs",
        "audio"
    )
    output_path = os.path.join(BASE_DIR, "phoneme_embeddings.json")

    # Safety checks
    if not os.path.exists(alignment_path):
        raise FileNotFoundError("❌ phoneme_alignment.json not found")

    if not os.path.exists(audio_root):
        raise FileNotFoundError(f"❌ Audio directory not found: {audio_root}")

    print(f"✅ Using audio directory: {audio_root}")

    # Load phoneme alignments
    with open(alignment_path, "r", encoding="utf-8") as f:
        alignments = json.load(f)

    results = []

    # Process each sentence
    for item in alignments:
        audio_file = item["audio_file"]
        audio_path = os.path.join(audio_root, audio_file)

        if not os.path.exists(audio_path):
            print(f"⚠️ Missing audio file: {audio_file}")
            continue

        # Load audio file (NOT directory)
        audio, sr = librosa.load(audio_path, sr=16000)

        phoneme_embeddings = []

        for ph in item["alignment"]:
            start = int(ph["start"] * sr)
            end = int(ph["end"] * sr)

            segment = audio[start:end]

            # Skip extremely short segments
            if len(segment) < sr * 0.02:
                continue

            emb = extract_embedding(segment, sr)

            phoneme_embeddings.append({
                "phoneme": ph["phoneme"],
                "embedding": emb.tolist()
            })

        results.append({
            "audio_file": audio_file,
            "phoneme_embeddings": phoneme_embeddings
        })

        print(f"✅ Processed {audio_file}")

    # Save output
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("🎉 Phoneme embeddings generated successfully!")


# --------------------------------------------------
# Entry point
# --------------------------------------------------
if __name__ == "__main__":
    main()
