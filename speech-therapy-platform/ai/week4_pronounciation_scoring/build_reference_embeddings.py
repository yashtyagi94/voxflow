import json
import os
import numpy as np
from collections import defaultdict

def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))

    embeddings_path = os.path.join(
        PROJECT_ROOT,
        "ai",
        "week3_embeddings",
        "phoneme_embeddings.json"
    )

    output_path = os.path.join(
        BASE_DIR,
        "reference_phoneme_embeddings.json"
    )

    # -------------------------------
    # Load phoneme embeddings
    # -------------------------------
    with open(embeddings_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    phoneme_vectors = defaultdict(list)

    # -------------------------------
    # Collect embeddings per phoneme
    # -------------------------------
    for item in data:
        for ph in item["phoneme_embeddings"]:
            phoneme = ph["phoneme"]
            vector = np.array(ph["embedding"])
            phoneme_vectors[phoneme].append(vector)

    # -------------------------------
    # Average embeddings
    # -------------------------------
    reference_embeddings = {}

    for phoneme, vectors in phoneme_vectors.items():
        avg_embedding = np.mean(vectors, axis=0)
        reference_embeddings[phoneme] = avg_embedding.tolist()

    # -------------------------------
    # Save
    # -------------------------------
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(reference_embeddings, f, indent=2)

    print("✅ Reference phoneme embeddings created!")
    print(f"📁 Saved to: {output_path}")
    print(f"🔢 Total phonemes: {len(reference_embeddings)}")

if __name__ == "__main__":
    main()
