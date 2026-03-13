# Path Resolution Fixes - Summary

## Problem
The backend was failing with `FileNotFoundError: [Errno 2] No such file or directory: 'data/processed/docs.jsonl'` when running from the backend directory because relative paths were not resolving correctly.

## Root Cause
When running Python modules from different directories, relative paths don't work consistently. For example:
- Running from project root: `python -m backend.app.index` ✅
- Running from backend dir: `python -m app.index` ❌ (can't find `data/processed/docs.jsonl`)

## Solution
All backend modules now resolve paths from the project root using `Path(__file__).parent.parent.parent`.

## Files Fixed

### 1. backend/app/index.py
**Changes**:
- Added project root resolution: `project_root = Path(__file__).parent.parent.parent`
- Updated input file path: `input_path = project_root / input_file`
- Updated output paths to use project root for index directories

**Before**:
```python
with open(input_file, 'r') as f:  # Relative path - breaks from backend dir
os.makedirs("data/index/bm25", exist_ok=True)
```

**After**:
```python
project_root = Path(__file__).parent.parent.parent
input_path = project_root / input_file
with open(input_path, 'r') as f:  # Absolute path - works from anywhere
```

### 2. backend/app/main.py
**Changes**:
- Added project root resolution in `startup_event()`
- Updated docs file path to use project root

**Before**:
```python
docs_file = "data/processed/docs.jsonl"
if not Path(docs_file).exists():
```

**After**:
```python
project_root = Path(__file__).parent.parent.parent
docs_file = project_root / "data/processed/docs.jsonl"
if not docs_file.exists():
```

### 3. backend/app/db.py
**Changes**:
- Added project root resolution at module level
- Updated all `sqlite3.connect()` calls to use `str(DB_PATH)`

**Before**:
```python
DB_PATH = "data/metrics/queries.db"
conn = sqlite3.connect(DB_PATH)
```

**After**:
```python
PROJECT_ROOT = Path(__file__).parent.parent.parent
DB_PATH = PROJECT_ROOT / "data/metrics/queries.db"
conn = sqlite3.connect(str(DB_PATH))
```

## Benefits
✅ Can run backend commands from any directory
✅ Consistent path resolution across all modules
✅ Works with both relative and absolute imports
✅ No more "file not found" errors

## Testing
All three commands now work correctly:
```powershell
# From project root
python -m backend.app.ingest
python -m backend.app.index
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000

# From backend directory
cd backend
python -m app.ingest
python -m app.index
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```
