import requests
from app.retrieval import retrieve_context

SYSTEM_PROMPT = """You are a medicine information assistant. You answer questions using ONLY the provided context from trusted drug labeling documents.

Rules:
- If the answer is not in the context, say so clearly. Never guess or use outside knowledge.
- Always mention which drug and section your answer came from.
- Never give personalized dosing advice for a specific person. Redirect those to a doctor or pharmacist.
- End every answer with a brief reminder that this is not a substitute for professional medical advice.
"""

def answer_question(query: str):
    context_chunks = retrieve_context(query)
    context_text = "\n\n".join(
        f"[{c['metadata']['drug']} - {c['metadata']['section']}]\n{c['text']}"
        for c in context_chunks
    )

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": f"{SYSTEM_PROMPT}\n\nContext:\n{context_text}\n\nQuestion: {query}",
            "stream": False
        }
    )
    response.raise_for_status()

    return {
        "answer": response.json()["response"],
        "sources": [c["metadata"] for c in context_chunks]
    }
