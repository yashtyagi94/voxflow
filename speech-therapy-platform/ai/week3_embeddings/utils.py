import librosa

def slice_audio(audio_path, start, end, sr=16000):
    audio, sr = librosa.load(audio_path, sr=sr)
    start_sample = int(start * sr)
    end_sample = int(end * sr)
    return audio[start_sample:end_sample]
