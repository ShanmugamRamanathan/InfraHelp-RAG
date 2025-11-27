# src/api.py
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from .rag_pipeline import RAG_answer
from .retriever import retrieve
from .llm_client import generate_answer

app = FastAPI()

class QueryRequest(BaseModel):
    query: str
    top_k: int = 3

@app.post("/query")
def query_endpoint(payload: QueryRequest):
    # Get retrieval results (structured)
    res = retrieve(payload.query, top_k=payload.top_k)
    docs = res["documents"][0]
    dists = res["distances"][0]
    metas = res["metadatas"][0]

    contexts = []
    for i, (doc, dist, meta) in enumerate(zip(docs, dists, metas)):
        contexts.append({
            "document": doc,
            "distance": dist,
            "metadata": meta
        })
    # Generate answer using LLM
    answer = generate_answer(docs, payload.query)
    # Return JSON-compatible
    return {"answer": answer, "contexts": contexts}