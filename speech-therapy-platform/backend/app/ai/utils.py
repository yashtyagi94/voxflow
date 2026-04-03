import json
import re
import numpy as np

def cosine_similarity(vec1, vec2):
    v1 = np.array(vec1)
    v2 = np.array(vec2)

    if np.linalg.norm(v1) == 0 or np.linalg.norm(v2) == 0:
        return 0.0

    return float(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)))


def extract_json_from_llm(text: str) -> dict:
    """
    Extract valid JSON from an LLM response that may contain
    markdown fences or extra text.
    """
    # Remove ```json ... ``` wrappers
    cleaned = re.sub(r"```json|```", "", text, flags=re.IGNORECASE).strip()

    # Try direct JSON parse
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass

    # Fallback: extract first JSON object found
    match = re.search(r"\{[\s\S]*\}", cleaned)
    if match:
        return json.loads(match.group())

    raise ValueError("No valid JSON found in LLM response")

def normalize_recommendations(data: dict) -> dict:
    # ---------- explanations ----------
    explanations = []
    raw_expl = data.get("explanation", {}).get("weak_phonemes", {})

    if isinstance(raw_expl, dict):
        for phoneme, text in raw_expl.items():
            explanations.append({
                "phoneme": phoneme,
                "explanation": text
            })
    elif isinstance(raw_expl, list):
        explanations = raw_expl  # already good

    # ---------- phoneme tips ----------
    phoneme_tips = data.get("phoneme_tips", {})
    if not isinstance(phoneme_tips, dict):
        phoneme_tips = {}

    # ---------- practice sentences ----------
    practice = data.get("practice_sentences", [])
    if isinstance(practice, dict):
        practice = practice.get("weak_phonemes", [])
    if not isinstance(practice, list):
        practice = []

    return {
        "explanations": explanations,
        "phoneme_tips": phoneme_tips,
        "practice_sentences": practice
    }
