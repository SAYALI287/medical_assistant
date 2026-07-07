from fastapi import FastAPI
from pydantic import BaseModel
from app.safety import check_safety
from app.rag_chain import answer_question

app = FastAPI(title="Medicine Information Assistant")

class Query(BaseModel):
    question: str

@app.post("/ask")
def ask(query: Query):
    safety = check_safety(query.question)
    if safety["blocked"]:
        return {"answer": safety["message"], "sources": []}
    return answer_question(query.question)

@app.get("/")
def health_check():
    return {"status": "Medicine Assistant API is running"}
