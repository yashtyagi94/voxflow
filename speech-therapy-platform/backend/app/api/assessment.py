from fastapi import APIRouter, UploadFile, Form
from app.db.mongo import db
from datetime import datetime
import whisper
import tempfile
import os
import uuid

os.environ["PATH"] += r";C:\Users\hp\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.0.1-full_build\bin"
# 🔹 Phoneme utilities
from app.ai.phoneme_analysis import extract_phonemes
from app.ai.phoneme_compare import compare_phonemes

router = APIRouter()
model = whisper.load_model("base")


@router.post("/assessment/upload")
async def upload_assessment(
    user_id: str = Form(...),
    sentence: str = Form(...),
    audio: UploadFile = None
):
    try:
        # ===============================
        # 1️⃣ SAVE AUDIO TEMPORARILY
        # ===============================
        file_ext = os.path.splitext(audio.filename)[1]

        with tempfile.NamedTemporaryFile(delete=False, suffix=file_ext) as tmp:
            tmp.write(await audio.read())
            audio_path = tmp.name

        print("Audio saved at:", audio_path)
        print("File exists:", os.path.exists(audio_path))
        # ===============================
        # 2️⃣ TRANSCRIBE USING WHISPER
        # ===============================
        result = model.transcribe(audio_path)
        spoken_text = result.get("text", "").strip()

        os.remove(audio_path)

        # ===============================
        # 3️⃣ BASIC SCORING LOGIC
        # ===============================
        if not spoken_text:
            base_score = 0
        else:
            base_score = min(
                100,
                int(len(spoken_text) / max(len(sentence), 1) * 100)
            )

        pronunciation = max(min(base_score, 100), 0)
        fluency = max(min(base_score - 5, 100), 0)
        clarity = max(min(base_score - 10, 100), 0)

        overall = int((pronunciation + fluency + clarity) / 3)

        # ===============================
        # 4️⃣ TEXT FEEDBACK
        # ===============================
        if overall >= 80:
            feedback = "Good clarity and pronunciation. Keep it up."
        elif overall >= 50:
            feedback = "Fair attempt. Focus on pronunciation and pacing."
        else:
            feedback = "Needs improvement. Focus on clear articulation."

        # ===============================
        # 5️⃣ PHONEME ANALYSIS
        # ===============================
        expected_phonemes = extract_phonemes(sentence)
        spoken_phonemes = extract_phonemes(spoken_text)

        phoneme_report = compare_phonemes(
            expected_phonemes,
            spoken_phonemes
        )

        phonemes_present = phoneme_report["present"]
        phonemes_missing = phoneme_report["missing"]

        # ===============================
        # 6️⃣ UPDATE CUMULATIVE PHONEME DIFFICULTY
        # ===============================
        for p in phonemes_missing:
            await db.users.update_one(
                {"_id": user_id},
                {"$inc": {f"phoneme_difficulty.{p}": 1}},
                upsert=True
            )

        # ===============================
        # 7️⃣ SESSION METADATA
        # ===============================
        session_id = str(uuid.uuid4())
        timestamp = datetime.utcnow()

        # ===============================
        # 8️⃣ SAVE ASSESSMENT RECORD
        # ===============================
        assessment_doc = {
            "session_id": session_id,
            "user_id": user_id,
            "sentence": sentence,
            "spoken_text": spoken_text,
            "scores": {
                "pronunciation": pronunciation,
                "fluency": fluency,
                "clarity": clarity,
                "overall": overall
            },
            "phonemes_present": phonemes_present,
            "phonemes_missing": phonemes_missing,
            "created_at": timestamp
        }

        await db.assessments.insert_one(assessment_doc)

        # ===============================
        # 9️⃣ FETCH CUMULATIVE DIFFICULTY
        # ===============================
        user = await db.users.find_one({"_id": user_id})
        cumulative_difficulty = (
            user.get("phoneme_difficulty", {}) if user else {}
        )

        # ===============================
        # 🔟 RESPONSE TO FRONTEND
        # ===============================
        return {
            "session_id": session_id,
            "user_id": user_id,
            "timestamp": timestamp.isoformat(),
            "recognized_text": spoken_text,
            "scores": {
                "pronunciation": pronunciation,
                "fluency": fluency,
                "clarity": clarity,
                "overall": overall
            },
            "feedback": feedback,
            "phonemes_present": phonemes_present,
            "phonemes_missing": phonemes_missing,
            "cumulative_phoneme_difficulty": cumulative_difficulty
        }

    except Exception as e:
        print("ASSESSMENT ERROR:", e)
        return {
            "session_id": None,
            "user_id": user_id,
            "timestamp": None,
            "recognized_text": "",
            "scores": {
                "pronunciation": 0,
                "fluency": 0,
                "clarity": 0,
                "overall": 0
            },
            "feedback": "Error analyzing speech.",
            "phonemes_present": [],
            "phonemes_missing": [],
            "cumulative_phoneme_difficulty": {}
        }
