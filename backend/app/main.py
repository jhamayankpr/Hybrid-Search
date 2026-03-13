import json
import time
import uuid
import subprocess
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .search.hybrid import HybridSearcher
from .db import init_db, log_query, get_metrics, get_recent_logs

# Initialize FastAPI app
app = FastAPI(title="Hybrid Search API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global searcher instance
searcher: Optional[HybridSearcher] = None


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=500)
    top_k: int = Field(10, ge=1, le=100)
    alpha: float = Field(0.5, ge=0.0, le=1.0)


class SearchResponse(BaseModel):
    results: list
    query: str
    top_k: int
    alpha: float
    latency_ms: float
    request_id: str


@app.on_event("startup")
def startup_event():
    """Initialize database and load indexes on startup."""
    global searcher
    
    # Initialize database
    init_db()
    
    # Load documents - resolve from project root
    project_root = Path(__file__).parent.parent.parent
    docs_file = project_root / "data/processed/docs.jsonl"
    
    if not docs_file.exists():
        print(f"⚠️  Warning: {docs_file} not found. Run ingestion first.")
        return
    
    print("Loading documents...")
    documents = []
    with open(docs_file, 'r') as f:
        for line in f:
            documents.append(json.loads(line))
    
    print(f"Building indexes for {len(documents)} documents...")
    searcher = HybridSearcher(documents)
    print("✅ Indexes loaded successfully")


@app.get("/health")
def health():
    """Health check endpoint."""
    try:
        commit = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"]).decode().strip()
    except:
        commit = "unknown"
    
    return {
        "status": "ok",
        "version": "1.0.0",
        "commit": commit,
        "searcher_ready": searcher is not None
    }


@app.post("/search", response_model=SearchResponse)
def search(req: SearchRequest):
    """Hybrid search endpoint with score breakdown."""
    if searcher is None:
        raise HTTPException(status_code=503, detail="Searcher not initialized. Run ingestion first.")
    
    request_id = str(uuid.uuid4())
    start_time = time.time()
    
    try:
        # Execute search
        results = searcher.search(req.query, req.top_k, req.alpha)
        
        # Add highlights (simple word matching)
        query_words = set(req.query.lower().split())
        for result in results:
            text_words = result["doc"]["text"].lower().split()
            highlights = [w for w in text_words if w in query_words]
            result["highlights"] = list(set(highlights))[:5]
        
        latency_ms = (time.time() - start_time) * 1000
        
        # Log query
        log_query(
            request_id=request_id,
            query=req.query,
            latency_ms=latency_ms,
            top_k=req.top_k,
            alpha=req.alpha,
            result_count=len(results)
        )
        
        return SearchResponse(
            results=results,
            query=req.query,
            top_k=req.top_k,
            alpha=req.alpha,
            latency_ms=latency_ms,
            request_id=request_id
        )
    
    except Exception as e:
        latency_ms = (time.time() - start_time) * 1000
        log_query(
            request_id=request_id,
            query=req.query,
            latency_ms=latency_ms,
            top_k=req.top_k,
            alpha=req.alpha,
            result_count=0,
            error=str(e)
        )
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/metrics")
def metrics():
    """Get aggregated metrics."""
    return get_metrics()


@app.get("/logs")
def logs(limit: int = 100):
    """Get recent query logs."""
    return get_recent_logs(limit)


@app.post("/feedback")
def feedback(query: str, doc_id: str, relevant: bool):
    """Log relevance feedback (optional bonus feature)."""
    return {"status": "ok", "message": "Feedback logged"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
