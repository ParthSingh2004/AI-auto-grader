from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.router import api_router
from app.db.database import Base, engine

# ✅ Import ALL models ONCE (for table creation)
from app.models import (
    user,
    submission,
    marks,
    model_answer,
    subject,
    classroom,
    teaching_assignment,
    subject_status
)

# ✅ Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Auto Grader")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ ROOT ROUTE FIRST
@app.get("/")
def root():
    return {"message": "AI Auto Grader Running 🚀"}

# ✅ INCLUDE ROUTERS AFTER
app.include_router(api_router)