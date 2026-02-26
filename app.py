from fastapi import FastAPI
from ingestion import ingest_data
from retrieval import HybridRetriever
from llm import generate_answer

app = FastAPI()

documents, metadata = ingest_data()
retriever = HybridRetriever(documents)

@app.get("/query")
def query_rag(q: str):
    retrieved_indices = retriever.retrieve(q)

    retrieved_chunks = [documents[i] for i in retrieved_indices]
    retrieved_sources = [metadata[i] for i in retrieved_indices]

    answer = generate_answer(q, retrieved_chunks)

    return {
        "answer": answer,
        "sources": retrieved_sources
    }