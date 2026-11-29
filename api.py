import time

from fastapi import FastAPI
from pydantic import BaseModel

from src.audit import log_request
from src.graph import ask_graph

app = FastAPI(title="ProofRAG API")


class AskRequest(BaseModel):
    question: str
    thread_id: str = "default"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(req: AskRequest):
    started_at = time.time()
    result = ask_graph(req.question, req.thread_id)
    log_request(req.thread_id, req.question, result, started_at)
    return result