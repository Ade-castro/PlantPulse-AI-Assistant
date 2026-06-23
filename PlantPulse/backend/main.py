from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from plant_rag import generate_rag_answer

app = FastAPI(title="PlantPulse API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "PlantPulse FastAPI backend is running"}

@app.post("/ask")
def ask_question(request: QuestionRequest):
    result = generate_rag_answer(request.question)
    return result