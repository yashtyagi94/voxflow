from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import auth, assessment, progress, dashboard, profile
from app.ai import recommendations

app = FastAPI(title="Speech Therapy Backend")

from app.api import profile
app.include_router(profile.router)


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router)
app.include_router(assessment.router)
app.include_router(progress.router)
app.include_router(dashboard.router)
app.include_router(profile.router)

app.include_router(
    recommendations.router,
    prefix="/ai",
    tags=["AI"]
)

@app.get("/")
async def root():
    return {"status": "Backend running 🚀"}
