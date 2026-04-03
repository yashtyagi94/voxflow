import pronouncing
import re

def extract_phonemes(sentence: str):
    words = re.findall(r"[a-zA-Z']+", sentence.lower())
    phonemes = []

    for word in words:
        phones = pronouncing.phones_for_word(word)
        if phones:
            phonemes.extend(phones[0].split())

    # Remove stress numbers (AH0 → AH)
    phonemes = [p.rstrip("012") for p in phonemes]

    return phonemes
