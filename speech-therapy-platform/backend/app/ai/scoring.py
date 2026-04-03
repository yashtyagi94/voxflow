import librosa
import numpy as np
import torch
from sklearn.metrics.pairwise import cosine_similarity
from transformers import Wav2Vec2Processor, Wav2Vec2Model
from app.ai.word_scoring import score_words
from app.ai.reference_loader import load_reference_embeddings
from app.ai.alignment_loader import load_alignment_for_sentence

processor = Wav2Vec2Processor.from_pretrained("facebook/wav2vec2-base-960h")
model = Wav2Vec2Model.from_pretrained("facebook/wav2vec2-base-960h")
model.eval()

REFERENCE_EMBEDDINGS = load_reference_embeddings()

def extract_embedding(audio_segment, sr):
    inputs = processor(
        audio_segment,
        sampling_rate=sr,
        return_tensors="pt",
        padding=True
    )
    with torch.no_grad():
        outputs = model(**inputs)

    return outputs.last_hidden_state.mean(dim=1).squeeze().numpy()

def score_pronunciation(audio_path: str, sentence: str) -> dict:
    audio, sr = librosa.load(audio_path, sr=16000)

    alignment = load_alignment_for_sentence(sentence)
    if not alignment:
        return {
            "phoneme_scores": {},
            "word_scores": {},
            "weak_phonemes": [],
            "overall_score": 0,
            "fluency": 0.0
        }

    phoneme_scores = {}

    for ph in alignment:
        phoneme = ph["phoneme"]

        if phoneme not in REFERENCE_EMBEDDINGS:
            continue

        start = int(ph["start"] * sr)
        end = int(ph["end"] * sr)

        segment = audio[start:end]
        if len(segment) < sr * 0.02:
            continue

        user_emb = extract_embedding(segment, sr)
        ref_emb = np.array(REFERENCE_EMBEDDINGS[phoneme])

        score = cosine_similarity(
            user_emb.reshape(1, -1),
            ref_emb.reshape(1, -1)
        )[0][0]

        phoneme_scores[phoneme] = round(float(score), 3)

    weak_phonemes = [p for p, s in phoneme_scores.items() if s < 0.7]

    overall_score = (
        int(np.mean(list(phoneme_scores.values())) * 100)
        if phoneme_scores else 0
    )

    fluency = round(overall_score / 100, 2)

    word_scores = score_words(sentence, phoneme_scores)

    return {
        "phoneme_scores": phoneme_scores,
        "word_scores": word_scores, 
        "weak_phonemes": weak_phonemes,
        "overall_score": overall_score,
        "fluency": fluency
    }
