# Backend Startup Guide

## Prerequisites
- Python 3.10+ installed
- Virtual environment activated: `.venv\Scripts\activate`
- All dependencies installed from `backend/requirements.txt`

## Step-by-Step Startup

### Step 1: Activate Virtual Environment
```powershell
.venv\Scripts\activate
```

### Step 2: Ingest Documents (One-time setup)
This processes raw documents into a searchable format:
```powershell
python -m backend.app.ingest
```
Expected output:
```
✅ Documents processed: 305
```

### Step 3: Build Indexes (One-time setup)
This creates BM25 and vector search indexes:
```powershell
python -m backend.app.index
```
Expected output:
```
Building indexes for 305 documents...
✅ Indexes built and saved to data/index/
```

### Step 4: Start Backend Server
This starts the FastAPI server on port 8000:
```powershell
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```
Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

## Troubleshooting

### Issue: "No module named 'rank_bm25'"
**Solution**: Ensure virtual environment is activated and dependencies are installed:
```powershell
.venv\Scripts\activate
pip install -r backend/requirements.txt
```

### Issue: "FileNotFoundError: data/processed/docs.jsonl"
**Solution**: Run the ingest step first:
```powershell
python -m backend.app.ingest
```

### Issue: "Connection refused" from frontend
**Solution**: Ensure backend is running on port 8000. Check that you ran Step 4.

## API Endpoints

Once running, the backend provides:
- `GET /health` - Health check
- `POST /search` - Hybrid search endpoint
- `GET /metrics` - Aggregated metrics
- `GET /logs` - Recent query logs

## Database

Query logs are stored in: `data/metrics/queries.db`
