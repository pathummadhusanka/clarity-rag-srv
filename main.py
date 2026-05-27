from fastapi import FastAPI
from pydantic import BaseModel

from rag.chunking import chunk_text
from rag.embeddings import embed
from rag.store import add
from rag.retrieval import search
from rag.llm import ask_llm

class Doc(BaseModel):
    text: str

class Query(BaseModel):
    question: str

app = FastAPI()


@app.get('/greet_llm')
def greet_llm():
	return {
		'response': ask_llm('Greet in maximum 5 words.')
    }


@app.post("/ingest")
def ingest(doc: Doc):
    chunks = chunk_text(doc.text)
    vectors = [embed(c) for c in chunks]

    add(chunks, vectors)

    return {"chunks": len(chunks)}

@app.post("/query")
def query(q: Query):
    results = search(q.question)

    context = "\n\n".join([r[0] for r in results])

    prompt = f"""
Use ONLY this context.

Context:
{context}

Question:
{q.question}

Answer clearly.
"""

    answer = ask_llm(prompt)

    return {
        "answer": answer,
        "sources": [
            {"text": r[0], "score": r[1]}
            for r in results
        ]
    }