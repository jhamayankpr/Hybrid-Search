# Complete Hybrid Search System - Full Startup Guide

## Overview
This is a hybrid search system with:
- **Backend**: FastAPI server with BM25 + semantic vector search
- **Frontend**: React + Vite web interface
- **Data**: 305 sample documents with 25 test queries

## Full Startup Process

### Phase 1: Backend Setup (Terminal 1)

#### 1.1 Navigate to project root
```powershell
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search"
```

#### 1.2 Activate virtual environment
```powershell
.venv\Scripts\activate
```
You should see `(.venv)` prefix in your terminal.

#### 1.3 Ingest documents (one-time)
```powershell
python -m backend.app.ingest
```
Expected: `✅ Documents processed: 305`

#### 1.4 Build indexes (one-time)
```powershell
python -m backend.app.index
```
Expected: `✅ Indexes built and saved to data/index/`

#### 1.5 Start backend server
```powershell
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```
Expected: `INFO: Uvicorn running on http://0.0.0.0:8000`

**Keep this terminal open!**

### Phase 2: Frontend Setup (Terminal 2)

#### 2.1 Open new PowerShell terminal

#### 2.2 Navigate to frontend
```powershell
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search\frontend\Hybrid-Search"
```

#### 2.3 Start frontend dev server
```powershell
npm run dev
```
Expected: `Local: http://localhost:5173/`

**Keep this terminal open!**

### Phase 3: Access the Application

#### 3.1 Open browser
Navigate to: `http://localhost:5173`

#### 3.2 You should see:
- **Search Page**: Search bar with results
- **KPI Page**: Performance metrics
- **Eval Page**: Evaluation metrics
- **Debug Page**: System information

## Testing the System

### Test 1: Basic Search
1. Go to Search page
2. Type: "machine learning"
3. Click Search
4. Should see results with scores

### Test 2: Check Metrics
1. Go to KPI page
2. Should see:
   - Total queries
   - Average latency
   - Top queries
   - Zero-result queries

### Test 3: Run Evaluation
1. Go to Eval page
2. Click "Run Evaluation"
3. Should see metrics like NDCG, MRR, Precision

## Stopping the System

### To stop backend:
In Terminal 1, press `Ctrl+C`

### To stop frontend:
In Terminal 2, press `Ctrl+C`

## Troubleshooting

### Backend won't start
```powershell
# Check if port 8000 is in use
netstat -ano | findstr :8000

# If in use, kill the process
taskkill /PID <PID> /F
```

### Frontend won't start
```powershell
# Clear node_modules and reinstall
Remove-Item -Recurse -Force node_modules
npm install
npm run dev
```

### "Connection refused" error in frontend
- Ensure backend is running (check Terminal 1)
- Ensure backend is on port 8000
- Check browser console for errors (F12)

### Database errors
```powershell
# Delete old database
Remove-Item -Force data/metrics/queries.db

# Restart backend (will recreate database)
```

## File Structure

```
Hybrid search/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI server
│   │   ├── ingest.py        # Document ingestion
│   │   ├── index.py         # Index building
│   │   ├── db.py            # Database operations
│   │   ├── eval.py          # Evaluation metrics
│   │   └── search/          # Search implementations
│   └── requirements.txt      # Python dependencies
├── frontend/
│   └── Hybrid-Search/
│       ├── src/
│       │   ├── pages/       # React pages
│       │   ├── components/  # React components
│       │   └── api/         # API client
│       └── package.json     # Node dependencies
└── data/
    ├── raw/                 # 305 sample documents
    ├── processed/           # Processed documents
    ├── index/               # Search indexes
    ├── metrics/             # Query logs database
    └── eval/                # Evaluation queries
```

## Next Steps

1. ✅ Backend running on port 8000
2. ✅ Frontend running on port 5173
3. ✅ Search interface accessible
4. Try different search queries
5. Check metrics and evaluation results
6. Customize as needed

## API Documentation

Backend API available at: `http://localhost:8000/docs`

Key endpoints:
- `POST /search` - Execute hybrid search
- `GET /metrics` - Get aggregated metrics
- `GET /logs` - Get recent query logs
- `GET /health` - Health check
