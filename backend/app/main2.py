import json
from fastapi import FastAPI
from pydantic import BaseModel

from app.search.bm25 import BM25Index
from app.search.vector import VectorIndex
from app.search.hybrid import combine

app = FastAPI()

bm25 = BM25Index()
vector = VectorIndex()

docs = []

with open("data/processed/docs.jsonl") as f:
    for line in f:
        docs.append(json.loads(line))

bm25.build(docs)
vector.build(docs)


class SearchRequest(BaseModel):

    query: str
    top_k: int = 10
    alpha: float = 0.5


@app.get("/health")
def health():

    return {"status": "ok"}


@app.post("/search")
def search(req: SearchRequest):

    bm = bm25.query(req.query, req.top_k)
    vc = vector.query(req.query, req.top_k)

    results = combine(bm, vc, req.alpha)

    return results[:req.top_k]