from fastapi import FastAPI
from pydantic import BaseModel
from app.router import classify_question, get_model
from app.models import generate_answer

app = FastAPI(title="LLM Router API")


class Query(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "LLM Router is running 🚀"}


@app.post("/ask")
def ask(query: Query):
    question = query.question

    complexity = classify_question(question)
    model = get_model(complexity)
    answer = generate_answer(question, model)

    return {
        "question": question,
        "complexity": complexity,
        "model_used": model,
        "answer": answer
    }