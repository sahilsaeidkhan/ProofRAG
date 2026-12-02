import time

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from src.audit import log_request
from src.graph import ask_graph

app = FastAPI(title="ProofRAG API")

# The demo web page lives on a different domain (Vercel), so the browser
# needs permission to call this API from there. The API is public and
# holds no accounts or cookies, so any origin is allowed.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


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
