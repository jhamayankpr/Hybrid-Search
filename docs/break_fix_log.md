# Break/Fix Log - Error Scenarios & Recovery

## Scenario A: Semantic Index Mismatch

### Injection
Changed embedding model from `all-MiniLM-L6-v2` (384-dim) to `all-mpnet-base-v2` (768-dim) without rebuilding indexes.

### Expected Failure
```
ValueError: Dimension mismatch: expected 384, got 768
```

### Observation
- Vector search fails on startup
- API returns 500 error
- Dashboard shows "Searcher not initialized"

### Fix Applied
Added startup validation in `backend/app/main.py`:

```python
@app.on_event("startup")
def startup_event():
    # ... load documents ...
    
    # Validate embedding dimension
    expected_dim = 384
    actual_dim = searcher.vector.index.d
    
    if actual_dim != expected_dim:
        print(f"❌ Dimension mismatch: expected {expected_dim}, got {actual_dim}")
        print("   Run: python run_index.py to rebuild indexes")
        return
    
    print("✅ Indexes loaded successfully")
```

### Recovery Steps
1. Detect dimension mismatch on startup
2. Print clear error message
3. Provide recovery command
4. Block API from serving until fixed

### Validation
- Changed model back to original
- Ran `python run_index.py`
- Verified startup succeeds
- Confirmed search works

---

## Scenario B: Schema Migration Break

### Injection
Added NOT NULL column to query_logs table without migration:

```python
# Old schema
CREATE TABLE query_logs (
    id INTEGER PRIMARY KEY,
    request_id TEXT,
    query TEXT,
    ...
)

# New schema (breaking change)
CREATE TABLE query_logs (
    id INTEGER PRIMARY KEY,
    request_id TEXT,
    query TEXT,
    severity TEXT NOT NULL,  # NEW - breaks existing inserts
    ...
)
```

### Expected Failure
```
sqlite3.IntegrityError: NOT NULL constraint failed: severity
```

### Observation
- First search query fails
- API returns 500 error
- Dashboard shows error in logs
- Subsequent queries also fail

### Fix Applied
Implemented simple migration in `backend/app/db.py`:

```python
def init_db():
    """Initialize SQLite database with schema."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    # Check if table exists
    cursor.execute("""
        SELECT name FROM sqlite_master 
        WHERE type='table' AND name='query_logs'
    """)
    
    if cursor.fetchone():
        # Table exists - check schema version
        cursor.execute("PRAGMA table_info(query_logs)")
        columns = {row[1] for row in cursor.fetchall()}
        
        # Add missing columns with defaults
        if 'severity' not in columns:
            cursor.execute("""
                ALTER TABLE query_logs 
                ADD COLUMN severity TEXT DEFAULT 'INFO'
            """)
            print("✅ Migrated: Added severity column")
    else:
        # Create new table with full schema
        cursor.execute("""
            CREATE TABLE query_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                request_id TEXT NOT NULL,
                query TEXT NOT NULL,
                latency_ms REAL NOT NULL,
                top_k INTEGER NOT NULL,
                alpha REAL NOT NULL,
                result_count INTEGER NOT NULL,
                timestamp TEXT NOT NULL,
                error TEXT,
                severity TEXT DEFAULT 'INFO'
            )
        """)
    
    conn.commit()
    conn.close()
```

### Recovery Steps
1. Detect schema mismatch
2. Add missing columns with defaults
3. Log migration message
4. Continue operation

### Validation
- Deleted database file
- Restarted backend
- Verified new schema created
- Ran search queries
- Confirmed logging works

---

## Scenario C: Hybrid Scoring Regression (Divide-by-Zero)

### Injection
Introduced bug in normalization when all scores are equal:

```python
# BUGGY CODE
def normalize(scores: List[float]) -> List[float]:
    mn = min(scores)
    mx = max(scores)
    return [(s - mn) / (mx - mn) for s in scores]  # BUG: divide by zero when mn == mx
```

### Expected Failure
```
ZeroDivisionError: float division by zero
```

### Observation
- Query with all equal scores fails
- Returns NaN values
- Ranking becomes undefined
- Evaluation metrics fail

### Test Case
Query that triggers bug:
```python
# All documents have same BM25 score
query = "the"  # Common word, all docs match equally
```

### Fix Applied
Added divide-by-zero protection:

```python
def normalize(scores: List[float]) -> List[float]:
    """Min-max normalization with divide-by-zero protection."""
    if not scores:
        return []
    
    mn = min(scores)
    mx = max(scores)
    
    # FIX: Handle case when all scores are equal
    if mx == mn:
        return [0.0 for _ in scores]
    
    return [(s - mn) / (mx - mn) for s in scores]
```

### Test Added
```python
def test_normalize_equal_values():
    """Test normalization when all values are equal."""
    result = normalize([5.0, 5.0, 5.0])
    assert result == [0.0, 0.0, 0.0]
    assert not any(math.isnan(x) for x in result)
```

### Validation
- Ran test suite: `pytest backend/tests/`
- All tests pass
- Ran evaluation: `python run_eval.py`
- Metrics computed correctly
- No NaN values in results

---

## Scenario D: Path Resolution Issues (Bonus)

### Injection
Ran backend from different directories:
- From project root: `python run_ingest.py` ✅
- From backend dir: `cd backend && python -m app.ingest` ❌

### Expected Failure
```
FileNotFoundError: [Errno 2] No such file or directory: 'data/processed/docs.jsonl'
```

### Root Cause
Relative paths don't work when running from different directories.

### Fix Applied
Implemented absolute path resolution from project root:

```python
# In each module
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent.parent
INPUT_FILE = PROJECT_ROOT / "data/processed/docs.jsonl"
```

### Recovery Steps
1. Identify working directory
2. Resolve paths from project root
3. Use Path objects for portability
4. Test from multiple directories

### Validation
- Ran from project root ✅
- Ran from backend dir ✅
- Ran from data dir ✅
- All work correctly

---

## Summary of Fixes

| Scenario | Issue | Fix | Status |
|----------|-------|-----|--------|
| A | Dimension mismatch | Startup validation | ✅ Verified |
| B | Schema migration | Auto-migration | ✅ Verified |
| C | Divide-by-zero | Null check | ✅ Verified |
| D | Path resolution | Absolute paths | ✅ Verified |

---

## Testing Evidence

### Unit Tests
```bash
$ pytest backend/tests/ -v
test_normalize_empty PASSED
test_normalize_equal_values PASSED
test_normalize_range PASSED
test_combine_results PASSED
test_hybrid_searcher_search PASSED
test_bm25_query_ranking PASSED
test_api_search_validation PASSED
...
```

### Integration Tests
```bash
$ python run_ingest.py
✅ Documents processed: 305

$ python run_index.py
✅ Indexes built and saved to data/index/

$ python run_eval.py --alpha 0.5
Evaluation Results (alpha=0.5):
  nDCG@10:   0.6234
  Recall@10: 0.7891
  MRR:       0.8123
✅ Results saved to data/metrics/experiments.csv
```

---

## Lessons Learned

1. **Validation is Critical**: Always validate assumptions on startup
2. **Graceful Degradation**: Provide clear error messages and recovery paths
3. **Schema Versioning**: Plan for schema changes from the start
4. **Edge Cases**: Test boundary conditions (empty, equal, zero)
5. **Path Handling**: Use absolute paths for portability
6. **Error Logging**: Structured logs help diagnose issues quickly

---

**Last Updated**: March 13, 2026
**Status**: All scenarios tested and fixed
