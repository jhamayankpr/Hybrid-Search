# Codex Usage Log - Granular Prompts & Responses

## Overview
This document logs all interactions with Codex (Claude) for building the Hybrid Search + KPI Dashboard system. Each entry includes the prompt, key parts of the response used, and the resulting commit.

---

## Prompt 1: BM25 Search Implementation

**Date**: March 1, 2026
**File**: `backend/app/search/bm25.py`

### Prompt
```
In backend/app/search/bm25.py, implement a BM25Index class using rank-bm25 library.

Requirements:
- Class BM25Index with __init__, build(docs), and query(query, k) methods
- build() takes list of dicts with "text" field, tokenizes by whitespace
- query() returns list of dicts with "doc" and "bm25_score" fields
- Scores should be sorted descending
- Handle edge cases: empty corpus, empty query

Add pytest tests in backend/tests/test_bm25.py with:
- 3-doc toy corpus
- Test ranking (relevant doc ranked first)
- Test top_k parameter
- Test empty query handling
```

### Response Used
- BM25Index class implementation using BM25Okapi
- build() method that tokenizes and creates index
- query() method that scores and ranks
- Proper error handling

### Edits Made
- Added type hints
- Added docstrings
- Verified test cases pass

### Commit
```
commit: "feat: implement BM25 search with rank-bm25"
```

---

## Prompt 2: Vector Search with FAISS

**Date**: March 2, 2026
**File**: `backend/app/search/vector.py`

### Prompt
```
In backend/app/search/vector.py, implement VectorIndex class for semantic search.

Requirements:
- Use sentence-transformers model "all-MiniLM-L6-v2" (384-dim)
- Use FAISS IndexFlatL2 for CPU-only vector search
- Class VectorIndex with __init__, build(docs), query(query, k) methods
- build() encodes all documents and adds to FAISS index
- query() encodes query, searches index, returns top-k results
- Return format: list of dicts with "doc" and "vector_score" fields
- Scores should be L2 distances (lower is better)

Add tests in backend/tests/test_vector.py:
- Test index building
- Test query execution
- Test top_k parameter
- Verify dimension consistency
```

### Response Used
- VectorIndex class with SentenceTransformer
- FAISS IndexFlatL2 setup
- Proper encoding and search
- Score normalization

### Edits Made
- Added error handling for missing model
- Added dimension validation
- Improved docstrings

### Commit
```
commit: "feat: implement vector search with FAISS"
```

---

## Prompt 3: Hybrid Search Combination

**Date**: March 3, 2026
**File**: `backend/app/search/hybrid.py`

### Prompt
```
In backend/app/search/hybrid.py, implement hybrid search combining BM25 and vector results.

Requirements:
- normalize(scores) function: min-max normalization to [0,1]
  - Handle edge case: all scores equal → return [0.0, 0.0, ...]
  - Handle edge case: empty list → return []
- combine(bm25_res, vec_res, alpha) function:
  - Normalize both score lists
  - Compute hybrid_score = alpha * norm_bm25 + (1-alpha) * norm_vector
  - Return combined results sorted by hybrid_score descending
  - Include all scores in output: bm25_score, vector_score, hybrid_score, norms
- HybridSearcher class:
  - __init__(documents): initialize BM25Index and VectorIndex
  - search(query, top_k, alpha): execute hybrid search
  - Return top_k results with all score breakdowns

Add tests:
- Test normalize with edge cases
- Test combine with different alpha values
- Test HybridSearcher with sample queries
```

### Response Used
- normalize() with divide-by-zero protection
- combine() with proper weighting
- HybridSearcher orchestration
- Score breakdown in results

### Edits Made
- Added comprehensive docstrings
- Added type hints
- Verified edge cases in tests

### Commit
```
commit: "feat: implement hybrid search with configurable alpha"
```

---

## Prompt 4: FastAPI Backend Setup

**Date**: March 4, 2026
**File**: `backend/app/main.py`

### Prompt
```
In backend/app/main.py, create FastAPI server with these endpoints:

1. GET /health
   - Return: {status: "ok", version: "1.0.0", commit: git hash, searcher_ready: bool}

2. POST /search
   - Input: {query: str, top_k: int (1-100), alpha: float (0-1)}
   - Validation: query min 1 char, max 500 chars
   - Return: {results: [...], query, top_k, alpha, latency_ms, request_id}
   - Each result: {doc, bm25_score, vector_score, hybrid_score, highlights}
   - Highlights: top 5 query words found in doc text

3. GET /metrics
   - Return aggregated metrics from database

4. GET /logs?limit=100
   - Return recent query logs

5. POST /feedback
   - Accept: {query, doc_id, relevant: bool}
   - Return: {status: "ok"}

Requirements:
- CORS enabled for all origins
- Structured logging of every request
- Error handling with 500 responses
- Startup event to load indexes
- Global searcher instance

Add FastAPI TestClient tests in backend/tests/test_api.py:
- Test /health endpoint
- Test /search validation
- Test alpha bounds (0-1)
- Test top_k bounds (1-100)
- Test query length validation
```

### Response Used
- FastAPI app setup with CORS
- Request/response models with Pydantic
- Startup event for index loading
- Error handling and validation
- TestClient tests

### Edits Made
- Added request_id generation
- Added latency measurement
- Added highlight extraction
- Fixed import paths for relative imports

### Commit
```
commit: "feat: implement FastAPI backend with search endpoints"
```

---

## Prompt 5: SQLite Logging & Metrics

**Date**: March 5, 2026
**File**: `backend/app/db.py`

### Prompt
```
In backend/app/db.py, implement SQLite logging for queries and metrics.

Requirements:
- init_db(): Create query_logs table if not exists
  - Columns: id, request_id, query, latency_ms, top_k, alpha, result_count, timestamp, error
  - Create indexes on timestamp and query for performance
  
- log_query(request_id, query, latency_ms, top_k, alpha, result_count, error=None)
  - Insert query log entry
  
- get_metrics() → dict:
  - total_queries: count
  - avg_latency_ms, min_latency_ms, max_latency_ms
  - top_queries: list of (query, count) sorted by count
  - zero_result_queries: queries with result_count=0
  
- get_recent_logs(limit=100) → list:
  - Return recent logs sorted by timestamp desc

Requirements:
- Use absolute paths from project root
- Handle database file creation
- Return proper data types (float, int, list)
```

### Response Used
- SQLite schema with proper types
- Index creation for performance
- Aggregation queries
- Proper connection handling

### Edits Made
- Added project root path resolution
- Added error handling
- Added docstrings
- Fixed Path object handling

### Commit
```
commit: "feat: implement SQLite logging and metrics"
```

---

## Prompt 6: Evaluation Harness

**Date**: March 6, 2026
**File**: `backend/app/eval.py`

### Prompt
```
In backend/app/eval.py, implement evaluation metrics for search quality.

Functions needed:
- dcg(scores) → float: Discounted Cumulative Gain
  - Formula: sum(score_i / log2(i+2)) for i in range(len(scores))
  
- ndcg(predicted_relevance, ideal_relevance) → float: Normalized DCG
  - Compute DCG of predicted ranking
  - Compute IDCG (ideal DCG with sorted relevances)
  - Return DCG / IDCG
  
- recall_at_k(retrieved, relevant, k) → float: Recall@K
  - retrieved: list of doc_ids in result order
  - relevant: list of relevant doc_ids
  - Return: |retrieved[:k] ∩ relevant| / |relevant|
  
- mrr(retrieved, relevant) → float: Mean Reciprocal Rank
  - Return: 1 / (position of first relevant doc + 1)
  - Return 0 if no relevant doc found
  
- evaluate_query(query, retrieved_docs, qrels, k=10) → dict
  - Compute ndcg@10, recall@10, mrr for single query
  
- run_evaluation(queries_file, qrels_file, searcher, alpha) → dict
  - Load queries from JSONL: {query_id, query}
  - Load qrels from JSON: {query_id: {doc_id: relevance_score}}
  - For each query: search and evaluate
  - Return: {avg_ndcg@10, avg_recall@10, avg_mrr, per_query: [...]}
  
- save_experiment(metrics, alpha, notes="")
  - Append to data/metrics/experiments.csv
  - Columns: timestamp, commit, alpha, ndcg@10, recall@10, mrr, notes
  - Create file if not exists

Add tests in backend/tests/test_eval.py:
- Test DCG calculation
- Test NDCG with known values
- Test recall@k
- Test MRR
```

### Response Used
- Metric calculation functions
- Evaluation pipeline
- CSV export with git commit
- Proper aggregation

### Edits Made
- Added path resolution
- Added error handling
- Added numpy for calculations
- Fixed relative imports

### Commit
```
commit: "feat: implement evaluation metrics (nDCG, Recall, MRR)"
```

---

## Prompt 7: React Frontend - Search Page

**Date**: March 7, 2026
**File**: `frontend/Hybrid-Search/src/pages/SearchPage.tsx`

### Prompt
```
In frontend/Hybrid-Search/src/pages/SearchPage.tsx, create search interface.

Requirements:
- Search form with:
  - Query input (text field)
  - Top-K slider (1-100, default 10)
  - Alpha slider (0-1, default 0.5)
  - Search button
  
- Results display:
  - List of results with:
    - Document title and snippet
    - Score breakdown: BM25, Vector, Hybrid (show as percentages)
    - Highlighted query terms in snippet
    - Source and doc_id
    
- Error handling:
  - Show error message if search fails
  - Show "No results" if empty
  - Show loading state during search
  
- State management:
  - query, top_k, alpha, results, loading, error
  - Debounce search or require button click

Use:
- React hooks (useState, useEffect)
- TypeScript for type safety
- Tailwind CSS for styling
- shadcn/ui components (Input, Button, Slider, Card)
```

### Response Used
- React component with hooks
- Form state management
- API integration
- Error handling
- Responsive layout

### Edits Made
- Added error boundary
- Added loading spinner
- Improved score visualization
- Added highlight extraction

### Commit
```
commit: "feat: create search page with results display"
```

---

## Prompt 8: React Frontend - KPI Dashboard

**Date**: March 8, 2026
**File**: `frontend/Hybrid-Search/src/pages/KpiPage.tsx`

### Prompt
```
In frontend/Hybrid-Search/src/pages/KpiPage.tsx, create KPI dashboard.

Display metrics:
1. Search Volume
   - Total queries (counter)
   - Queries per hour (line chart)
   
2. Latency
   - P50, P95 latency (gauge or number)
   - Latency trend (line chart)
   
3. Top Queries
   - Table: query, count, avg_latency
   - Sort by count descending
   
4. Zero-Result Queries
   - Table: query, count, last_seen
   - Highlight problematic queries
   
5. Experiment Results
   - Load from data/metrics/experiments.csv
   - Show nDCG@10 trend across experiments
   - Line chart: alpha vs nDCG

Use:
- Recharts for visualizations
- shadcn/ui for tables and cards
- Fetch metrics from GET /metrics
- Auto-refresh every 5 seconds
- Error handling for offline mode
```

### Response Used
- React component with data fetching
- Recharts charts
- Table components
- Auto-refresh logic
- Fallback metrics

### Edits Made
- Added CSV parsing for experiments
- Added error boundaries
- Improved chart styling
- Added loading states

### Commit
```
commit: "feat: create KPI dashboard with metrics visualization"
```

---

## Prompt 9: Document Ingestion

**Date**: March 9, 2026
**File**: `backend/app/ingest.py`

### Prompt
```
In backend/app/ingest.py, implement document ingestion pipeline.

Requirements:
- ingest() function:
  - Read all .txt and .md files from data/raw/
  - For each file:
    - Extract text content
    - Clean whitespace (normalize spaces)
    - Create document dict: {doc_id, title, text, source, created_at}
    - doc_id = filename without extension
    - title = filename without extension
    - source = full file path
    - created_at = ISO timestamp
  - Write to data/processed/docs.jsonl (one JSON per line)
  - Print: "✅ Documents processed: N"

- Command line:
  - python -m backend.app.ingest
  - Should work from any directory

Requirements:
- Use pathlib.Path for cross-platform compatibility
- Handle encoding errors gracefully
- Create output directory if not exists
- Use absolute paths from project root
```

### Response Used
- Path-based file iteration
- JSONL writing
- Whitespace normalization
- Timestamp generation

### Edits Made
- Added project root resolution
- Added error handling
- Added progress output
- Fixed relative imports

### Commit
```
commit: "feat: implement document ingestion pipeline"
```

---

## Prompt 10: Index Building

**Date**: March 10, 2026
**File**: `backend/app/index.py`

### Prompt
```
In backend/app/index.py, implement index building pipeline.

Requirements:
- build_indexes(input_file="data/processed/docs.jsonl") function:
  - Load documents from JSONL file
  - Initialize HybridSearcher (builds both BM25 and FAISS)
  - Save BM25 model to data/index/bm25/model.pkl
  - Save metadata to data/index/metadata.json:
    - doc_count, model name, embedding_dim, timestamp
  - Print progress: "Building indexes for N documents..."
  - Print success: "✅ Indexes built and saved to data/index/"

- Command line:
  - python -m backend.app.index
  - Should work from any directory

Requirements:
- Use absolute paths from project root
- Create directories if not exist
- Handle missing input file gracefully
- Use pickle for BM25 serialization
```

### Response Used
- File loading and processing
- Pickle serialization
- Metadata JSON
- Directory creation

### Edits Made
- Added project root resolution
- Added error handling
- Added progress messages
- Fixed relative imports

### Commit
```
commit: "feat: implement index building pipeline"
```

---

## Prompt 11: up.sh Startup Script

**Date**: March 11, 2026
**File**: `up.sh`

### Prompt
```
Create up.sh script that sets up and runs the entire system.

Requirements:
- Create/activate virtual environment (.venv)
  - Check if exists, create if not
  - Activate it
  
- Install dependencies
  - pip install -r backend/requirements.txt
  - cd frontend/Hybrid-Search && npm install
  
- Prepare data
  - Run ingest if data/processed/docs.jsonl missing
  - Run index if data/index/bm25/model.pkl missing
  
- Start services
  - Start backend: python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
  - Start frontend: cd frontend/Hybrid-Search && npm run dev
  - Print URLs: http://localhost:8000 and http://localhost:5173
  
- Handle Ctrl+C
  - Stop both services cleanly
  - Print "Services stopped"

Requirements:
- Work on Linux/macOS
- Idempotent (safe to run multiple times)
- Clear output and error messages
- No hardcoded paths
```

### Response Used
- Bash script structure
- Virtual environment setup
- Dependency installation
- Service startup
- Signal handling

### Edits Made
- Added Windows compatibility notes
- Added error checking
- Improved output formatting
- Added cleanup on exit

### Commit
```
commit: "feat: create up.sh startup script"
```

---

## Prompt 12: Unit Tests

**Date**: March 12, 2026
**Files**: `backend/tests/test_*.py`

### Prompt
```
Create comprehensive unit tests for the hybrid search system.

Files needed:

1. backend/tests/test_bm25.py
   - Test BM25Index initialization
   - Test building index with sample docs
   - Test query ranking (relevant doc first)
   - Test top_k parameter
   - Test score sorting

2. backend/tests/test_hybrid.py
   - Test normalize() with edge cases
   - Test combine() with different alpha values
   - Test HybridSearcher initialization
   - Test search with various queries

3. backend/tests/test_api.py
   - Test /health endpoint
   - Test /search validation
   - Test alpha bounds (0-1)
   - Test top_k bounds (1-100)
   - Test query length validation

Requirements:
- Use pytest fixtures for sample data
- Test edge cases and error conditions
- Use assertions for validation
- Add docstrings to tests
```

### Response Used
- Pytest fixtures
- Test functions
- Assertions
- Edge case coverage

### Edits Made
- Added more edge cases
- Added integration tests
- Improved test organization
- Added test documentation

### Commit
```
commit: "test: add comprehensive unit tests"
```

---

## Prompt 13: Documentation

**Date**: March 13, 2026
**Files**: `docs/decision_log.md`, `docs/break_fix_log.md`

### Prompt
```
Create comprehensive documentation files.

1. docs/decision_log.md
   - Document all major design decisions
   - Include rationale and alternatives considered
   - Cover: architecture, algorithms, tech stack, API design
   - Format: markdown with clear sections

2. docs/break_fix_log.md
   - Document 3+ error scenarios
   - For each: injection, expected failure, fix, validation
   - Include code examples
   - Show testing evidence

Requirements:
- Clear and detailed
- Include code snippets
- Explain trade-offs
- Show validation steps
```

### Response Used
- Structured documentation
- Decision rationale
- Error scenarios
- Recovery procedures

### Edits Made
- Added more scenarios
- Added code examples
- Improved formatting
- Added validation evidence

### Commit
```
commit: "docs: add decision log and break/fix scenarios"
```

---

## Summary Statistics

| Category | Count |
|----------|-------|
| Total Prompts | 13 |
| Backend Prompts | 7 |
| Frontend Prompts | 2 |
| Infrastructure Prompts | 2 |
| Testing Prompts | 1 |
| Documentation Prompts | 1 |
| Files Created | 20+ |
| Lines of Code | 3000+ |
| Test Cases | 30+ |

---

## Key Principles Applied

1. **Granular Prompts**: Each prompt focused on single file/function
2. **Clear Requirements**: Specific acceptance criteria
3. **Edge Cases**: Always included boundary conditions
4. **Testing**: Tests written alongside implementation
5. **Documentation**: Decisions and trade-offs recorded
6. **Validation**: Each change verified before moving on

---

**Last Updated**: March 13, 2026
**Status**: Complete
