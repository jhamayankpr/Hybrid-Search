# Hybrid Search + KPI Dashboard System

A production-ready hybrid search engine combining BM25 (lexical) and semantic vector search with a comprehensive KPI dashboard. Built for CPU-only deployment with full observability.

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Git

### Run Everything

**Windows:**
```bash
up.bat
```

**Linux/macOS:**
```bash
./up.sh
```

Access Points:
- Frontend: http://localhost:5173
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Architecture

### Hybrid Search Pipeline

1. BM25 Index (Lexical) - rank-bm25 for keyword matching
2. Vector Index (Semantic) - all-MiniLM-L6-v2 + FAISS
3. Hybrid Scoring: `hybrid = alpha * norm_bm25 + (1-alpha) * norm_vector`

### API Endpoints

- GET /health - Health check
- POST /search - Hybrid search with score breakdown
- GET /metrics - KPI metrics
- GET /logs - Query logs

## Running Tests

```bash
cd backend
pytest
```

## Running Evaluation

```bash
python -m backend.app.eval --alpha 0.5
```

## Tech Stack

Backend: FastAPI, rank-bm25, sentence-transformers, faiss-cpu, SQLite
Frontend: React, Vite, TypeScript, Recharts

## Documentation

- docs/architecture.md - System design
- docs/decision_log.md - Design decisions
- docs/codex_log.md - AI usage log
- docs/break_fix_log.md - Error scenarios
