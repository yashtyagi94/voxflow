import librosa
import soundfile as sf
import numpy as np
import os
import uuid

def clean_audio(
    input_path: str,
    output_dir: str = "uploads/cleaned",
    target_sr: int = 16000
) -> tuple[str, float]:
    """
    Cleans audio by:
    - Resampling to 16kHz
    - Normalization
    - Silence trimming

    Returns:
    - cleaned_audio_path
    - duration (seconds)
    """

    os.makedirs(output_dir, exist_ok=True)

    # Load audio
    audio, sr = librosa.load(input_path, sr=target_sr)

    if audio is None or len(audio) == 0:
        raise ValueError("Empty audio file")

    # Normalize amplitude
    max_val = np.max(np.abs(audio))
    if max_val > 0:
        audio = audio / max_val

    # Trim silence
    audio, _ = librosa.effects.trim(audio, top_db=25)

    if audio is None or len(audio) == 0:
        raise ValueError("Audio became empty after trimming")

    duration = round(len(audio) / target_sr, 2)

    # Save cleaned audio
    cleaned_filename = f"{uuid.uuid4()}.wav"
    cleaned_path = os.path.join(output_dir, cleaned_filename)

    sf.write(cleaned_path, audio, target_sr)

    return cleaned_path, duration
