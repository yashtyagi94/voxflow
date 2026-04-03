# 🎙️ VoxFlow — AI-Powered Speech Therapy Platform

🚀 Built as part of the **Infosys Springboard AI Internship**, VoxFlow is an AI-driven speech therapy platform that helps users improve pronunciation through automated speech analysis and personalized feedback.

---

## 🌟 Features

- 🎤 Speech recording & assessment  
- 🧠 AI-powered pronunciation analysis  
- 📊 Progress tracking & performance insights  
- 🎯 Personalized sentence recommendations  
- 🔐 User authentication & session management  

---

## 🧠 How It Works

The platform processes speech through an AI pipeline:
Audio Input
→ Whisper Speech-to-Text
→ Phoneme Extraction
→ Pronunciation Comparison
→ Scoring & Weak Phoneme Detection
→ AI Feedback Generation (Groq API)


Each assessment provides:
- Pronunciation score  
- Missing / incorrect phonemes  
- Improvement suggestions  
- Historical tracking  

---

## 🔧 Backend Architecture

Built using **FastAPI** with a modular structure:

- Authentication & user management  
- Speech assessment APIs  
- Progress tracking endpoints  
- Recommendation engine  

📦 **Database:** MongoDB  

Stores:
- User data  
- Assessment history  
- Phoneme-level analysis  
- Progress metrics  

---

## 🎙️ AI Components

- Whisper-based speech transcription  
- Phoneme-level pronunciation analysis  
- Embedding-based scoring  
- Weak phoneme detection  
- Adaptive recommendation engine  

The system identifies recurring pronunciation mistakes and suggests targeted practice sentences.

---

## 📊 Progress Tracking

- 📈 Average pronunciation score  
- 🔥 Daily practice streak  
- ⚠️ Most problematic phonemes  
- 🗂 Assessment history  

---

## ⚙️ Tech Stack

- **Backend:** FastAPI (Python)  
- **Database:** MongoDB  
- **Speech AI:** OpenAI Whisper  
- **AI Feedback:** Groq API  
- **Architecture:** Async APIs + Modular Design  

---

## 📁 Project Structure

VoxFlow/
│
├── speech-therapy-platform/
│
│ ├── backend/ # FastAPI backend
│ │ ├── app/
│ │ │ ├── api/ # API routes (auth, assessment, dashboard, etc.)
│ │ │ ├── ai/ # Core AI pipeline (phoneme analysis, scoring, recommendations)
│ │ │ ├── core/ # Config & database setup
│ │ │ ├── db/ # MongoDB connection
│ │ │ ├── models/ # Database models
│ │ │ ├── schemas/ # Pydantic schemas
│ │ │ ├── services/ # Business logic (AI services)
│ │ │ ├── utils/ # Utility functions (security, helpers)
│ │ │ └── main.py # Entry point
│ │ │
│ │ ├── requirements.txt
│ │ └── .env # Environment variables (ignored)
│ │
│ ├── frontend/ # Web UI (HTML, CSS, JS)
│ │ ├── index.html
│ │ ├── assessment.html
│ │ ├── dashboard.html
│ │ ├── progress.html
│ │ ├── recommendations.html
│ │ ├── profile.html
│ │ ├── login.html / register.html
│ │ ├── script.js
│ │ └── css/
│ │ ├── style.css
│ │ └── auth.css
│ │
│ ├── ai/ # Experimental AI pipeline & research work
│   ├── dataset/ # Audio samples & transcripts
│   ├── week1_phoneme_data/
│   ├── week2_audio_alignment/
│   ├── week3_embeddings/
│   ├── week4_pronunciation_scoring/
│   ├── input_audio/
│   ├── output/
│   └── run_pipeline.py
│ 
│
└── README.md # Main project documentation

---

## 🚀 Getting Started

### 1. Clone the repository
git clone https://github.com/your-username/voxflow.git

cd voxflow/speech-therapy-platform

### 2. Setup backend
cd backend
pip install -r requirements.txt


### 3. Run server
uvicorn app.main:app --reload


### 4. Run frontend
Open `index.html` in your browser or use Live Server.

---

## 🔐 Environment Variables

Create a `.env` file in backend:
MONGODB_URI=..
DATABASE_NAME=..
GROQ_API_KEY=..


---

## 💡 Key Learnings

- Integrating AI models into real-world backend systems  
- Designing scalable async APIs with FastAPI  
- Building phoneme-level speech analysis pipelines  
- Creating personalized recommendation systems  

---

## 🤝 Connect

Open to discussions on AI, backend systems, and speech technologies.

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
