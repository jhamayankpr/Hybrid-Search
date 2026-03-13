# Architecture Overview

## System Components

### 1. Data Pipeline
- **Ingestion**: Loads .txt/.md files from `data/raw/` and normalizes to JSONL
- **Indexing**: Builds BM25 (lexical) and FAISS (semantic) indexes

### 2. Search Engine
- **BM25Index**: Keyword-based scoring using rank-bm25
- **VectorIndex**: Semantic search using sentence-transformers (all-MiniLM-L6-v2)
- **Hybrid Scoring**: Combines normalized BM25 + vector scores with configurable alpha

### 3. API Layer (FastAPI)
- `GET /health`: Health check with version info
- `POST /search`: Hybrid search with score breakdown
- `GET /metrics`: Request metrics and latency stats
- `POST /feedback`: Log relevance feedback (optional)

### 4. Storage
- **SQLite**: Query logs, metrics, and request tracking
- **Filesystem**: Index artifacts (BM25 pickle, FAISS index, metadata)

### 5. Dashboard (React + Vite)
- Search page with score breakdown
- KPI page with latency/volume charts
- Evaluation page with nDCG trends
- Debug page with structured logs

## Hybrid Scoring Strategy

Formula: `hybrid_score = alpha * norm_bm25 + (1 - alpha) * norm_vector`

**Normalization**: Min-max scaling per result set
- Handles edge cases (all scores equal → return 0)
- Prevents divide-by-zero errors

**Alpha tuning**: 
- alpha=1.0: Pure BM25 (keyword matching)
- alpha=0.0: Pure semantic
- alpha=0.5-0.7: Balanced (recommended)

## Data Flow

1. User submits query → FastAPI `/search`
2. Query both BM25 and Vector indexes in parallel
3. Normalize scores independently
4. Combine with alpha weighting
5. Log request to SQLite
6. Return ranked results with score breakdown
