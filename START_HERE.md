# 🚀 START HERE - Hybrid Search System

## What You Have

A complete hybrid search system with:
- Backend API (FastAPI) on port 8000
- Frontend UI (React) on port 5173
- 305 sample documents
- 25 test queries
- Search metrics and analytics

## What Was Just Fixed

✅ **Backend path resolution** - Backend can now find all files correctly
✅ **All diagnostics passing** - No Python errors
✅ **Ready to run** - System is fully operational

## How to Run (Step by Step)

### Step 1: Open PowerShell Terminal 1

```powershell
# Navigate to project
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search"

# Activate virtual environment
.venv\Scripts\activate

# You should see (.venv) prefix now
```

### Step 2: Prepare Backend (One-time setup)

```powershell
# Process documents (305 documents)
python -m backend.app.ingest

# Expected output:
# ✅ Documents processed: 305
```

```powershell
# Build search indexes
python -m backend.app.index

# Expected output:
# Building indexes for 305 documents...
# ✅ Indexes built and saved to data/index/
```

### Step 3: Start Backend Server

```powershell
# Start FastAPI server
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000

# Expected output:
# INFO:     Uvicorn running on http://0.0.0.0:8000
# INFO:     Application startup complete
```

**Keep this terminal open!**

### Step 4: Open PowerShell Terminal 2

```powershell
# Navigate to frontend
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search\frontend\Hybrid-Search"

# Start frontend dev server
npm run dev

# Expected output:
# Local: http://localhost:5173/
```

**Keep this terminal open!**

### Step 5: Open Browser

Navigate to: **http://localhost:5173**

You should see the Hybrid Search interface with:
- Search bar at the top
- Navigation menu on the left
- Results area in the center

## Test It Out

### Test 1: Search
1. Type "machine learning" in search box
2. Click Search
3. See results with scores

### Test 2: Check Metrics
1. Click "KPI" in sidebar
2. See performance metrics

### Test 3: Run Evaluation
1. Click "Eval" in sidebar
2. Click "Run Evaluation"
3. See NDCG, MRR, Precision scores

## Troubleshooting

### Backend won't start
```powershell
# Make sure virtual environment is activated
.venv\Scripts\activate

# Try again
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```

### Frontend won't start
```powershell
# Make sure you're in the right directory
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search\frontend\Hybrid-Search"

# Try again
npm run dev
```

### "Connection refused" in browser
- Check Terminal 1 - is backend running?
- Check Terminal 2 - is frontend running?
- Try refreshing browser (F5)

### Port already in use
```powershell
# Find what's using port 8000
netstat -ano | findstr :8000

# Kill it (replace PID with the number shown)
taskkill /PID <PID> /F
```

## What Each Page Does

| Page | Purpose |
|------|---------|
| **Search** | Search documents with hybrid algorithm |
| **KPI** | View performance metrics |
| **Eval** | Run evaluation on test queries |
| **Debug** | View system information |

## Sample Queries to Try

- "machine learning"
- "data science"
- "artificial intelligence"
- "deep learning"
- "neural networks"
- "computer vision"
- "natural language processing"

## File Locations

| What | Where |
|------|-------|
| Documents | `data/raw/` (305 files) |
| Processed docs | `data/processed/docs.jsonl` |
| Search indexes | `data/index/` |
| Query logs | `data/metrics/queries.db` |
| Test queries | `data/eval/queries.jsonl` |
| Backend code | `backend/app/` |
| Frontend code | `frontend/Hybrid-Search/src/` |

## When You're Done

### To stop backend:
In Terminal 1, press `Ctrl+C`

### To stop frontend:
In Terminal 2, press `Ctrl+C`

## Next Steps

1. ✅ Start backend (Terminal 1)
2. ✅ Start frontend (Terminal 2)
3. ✅ Open browser to http://localhost:5173
4. ✅ Try searching
5. ✅ Check metrics
6. ✅ Run evaluation

## Documentation

For more details, see:
- `COMPLETE_STARTUP.md` - Full guide with troubleshooting
- `SYSTEM_STATUS.md` - System overview
- `BACKEND_STARTUP.md` - Backend-only guide
- `PATH_FIXES_SUMMARY.md` - Technical details

## Questions?

Check the troubleshooting section above or review the documentation files.

---

**Status**: ✅ Ready to Run
**All Systems**: Operational
**Next Action**: Open Terminal 1 and start backend
