# Design Decision Log

## 1. Hybrid Search Architecture

### Decision: Combine BM25 + Semantic Search
**Rationale**: 
- BM25 excels at keyword matching and is fast
- Semantic search captures meaning and intent
- Hybrid approach provides best of both worlds
- Allows tuning via alpha parameter

### Implementation:
- BM25: rank-bm25 library (pure Python, CPU-friendly)
- Semantic: sentence-transformers (all-MiniLM-L6-v2) + FAISS
- Hybrid scoring: `hybrid = alpha * norm_bm25 + (1-alpha) * norm_vector`

## 2. Normalization Strategy

### Decision: Min-Max Normalization
**Rationale**:
- Scales scores to [0, 1] range
- Handles divide-by-zero when all scores equal
- Simple and interpretable
- Preserves ranking order

### Alternative Considered:
- Z-score normalization: More sensitive to outliers
- Softmax: Requires exponentials, less interpretable

### Implementation:
```python
def normalize(scores):
    if not scores or min == max:
        return [0.0] * len(scores)
    return [(s - min) / (max - min) for s in scores]
```

## 3. Embedding Model Selection

### Decision: all-MiniLM-L6-v2
**Rationale**:
- Only 22MB, runs on CPU
- 384-dimensional embeddings
- Good semantic understanding
- Widely used and well-tested

### Alternatives Rejected:
- BERT-base: Too large (440MB)
- GPT embeddings: Requires API
- Custom embeddings: Overkill for this task

## 4. Vector Index: FAISS vs hnswlib

### Decision: FAISS (IndexFlatL2)
**Rationale**:
- Mature, production-ready
- CPU-optimized
- Simple L2 distance metric
- Good for small-medium corpora (305 docs)

### Trade-offs:
- IndexFlatL2: O(n) search, simple, no tuning
- IndexIVF: Faster but requires tuning
- For 305 docs, flat index is sufficient

## 5. Storage: SQLite for Logs

### Decision: SQLite
**Rationale**:
- No external dependencies
- File-based, portable
- Sufficient for query logging
- Easy to query and analyze

### Schema:
```sql
CREATE TABLE query_logs (
    id INTEGER PRIMARY KEY,
    request_id TEXT,
    query TEXT,
    latency_ms REAL,
    top_k INTEGER,
    alpha REAL,
    result_count INTEGER,
    timestamp TEXT,
    error TEXT
)
```

## 6. Frontend Framework: React + Vite

### Decision: React + Vite
**Rationale**:
- Fast development experience
- Component-based architecture
- TypeScript support
- Vite for fast builds

### UI Components:
- shadcn/ui for consistent design
- Recharts for metrics visualization
- Tailwind CSS for styling

## 7. API Design

### Decision: RESTful with JSON
**Rationale**:
- Simple and standard
- Easy to test and debug
- Good for this use case

### Endpoints:
- GET /health: System status
- POST /search: Hybrid search
- GET /metrics: Aggregated KPIs
- GET /logs: Query history
- POST /feedback: Relevance feedback

### Response Format:
```json
{
  "results": [
    {
      "doc": {...},
      "bm25_score": 10.5,
      "vector_score": 0.85,
      "hybrid_score": 0.675,
      "highlights": ["keyword1", "keyword2"]
    }
  ],
  "query": "...",
  "latency_ms": 45.2,
  "request_id": "uuid"
}
```

## 8. Evaluation Metrics

### Decision: nDCG@10, Recall@10, MRR
**Rationale**:
- nDCG: Measures ranking quality
- Recall: Measures coverage
- MRR: Measures first relevant result position

### Qrels Format:
```json
{
  "query_id": {
    "doc_id": relevance_score
  }
}
```
- 2: Highly relevant
- 1: Somewhat relevant
- 0: Not relevant

## 9. Error Handling Strategy

### Decision: Graceful Degradation
**Rationale**:
- Validation on input
- Clear error messages
- Fallback to defaults
- Structured error logging

### Error Scenarios:
1. Missing indexes: Block startup with clear message
2. Invalid query: Return 400 with validation error
3. Search failure: Return 500 with error details
4. Database error: Log and continue

## 10. Testing Strategy

### Decision: Unit + Contract Tests
**Rationale**:
- Unit tests for core logic
- Contract tests for API
- Pytest for simplicity

### Coverage:
- BM25 scoring and ranking
- Vector search
- Hybrid combination
- API endpoints
- Evaluation metrics

## 11. Deployment: Single Machine

### Decision: Local CPU-only
**Rationale**:
- No GPU required
- No cloud dependencies
- Reproducible on any laptop
- Single up.sh script

### Requirements:
- Python 3.10+
- Node.js 18+
- ~500MB RAM
- ~100MB disk

## 12. Logging Strategy

### Decision: Structured JSON Logs
**Rationale**:
- Machine-readable
- Easy to parse and analyze
- Includes all relevant context
- Supports filtering and aggregation

### Log Fields:
- request_id: Unique identifier
- query: Search query
- latency_ms: Response time
- top_k: Number of results
- alpha: Hybrid weight
- result_count: Results returned
- error: Error message if any
- timestamp: ISO format

## 13. Configuration Management

### Decision: Environment Variables + Defaults
**Rationale**:
- Flexible for different environments
- Sensible defaults for development
- No hardcoded paths

### Key Configs:
- EMBEDDING_MODEL: all-MiniLM-L6-v2
- VECTOR_DIM: 384
- DEFAULT_ALPHA: 0.5
- DEFAULT_TOP_K: 10

## 14. Data Pipeline

### Decision: Ingest → Process → Index
**Rationale**:
- Separation of concerns
- Reusable components
- Easy to debug

### Steps:
1. Ingest: Load raw documents
2. Process: Normalize and clean
3. Index: Build BM25 + FAISS indexes
4. Serve: API queries indexes

## 15. Reproducibility

### Decision: Single up.sh Script
**Rationale**:
- One command to run everything
- Idempotent (safe to run multiple times)
- Clear output and error messages
- Works on fresh clone

### Features:
- Creates virtual environment
- Installs dependencies
- Runs ingest/index if needed
- Starts backend and frontend
- Prints URLs

---

## Summary of Key Trade-offs

| Decision | Chosen | Alternative | Reason |
|----------|--------|-------------|--------|
| Search | BM25 + Semantic | Elasticsearch | CPU-only, simple |
| Normalization | Min-Max | Z-score | Interpretable, robust |
| Embeddings | all-MiniLM-L6-v2 | BERT | Small, fast |
| Vector Index | FAISS Flat | HNSW | Simple, sufficient |
| Storage | SQLite | PostgreSQL | No external deps |
| Frontend | React + Vite | Streamlit | Better UX |
| API | REST | GraphQL | Simpler for this scope |
| Testing | Pytest | unittest | More Pythonic |

---

**Last Updated**: March 13, 2026
**Status**: Complete
