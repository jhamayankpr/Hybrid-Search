# Troubleshooting Guide

## Red Error Messages in Frontend

### Error: "Backend not running"

**Cause**: The FastAPI backend is not running on port 8000.

**Solution**:
```bash
# Terminal 1
cd backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Error: "Search failed"

**Cause**: Backend is running but search failed.

**Check**:
1. Backend terminal for error messages
2. Browser console (F12) for details
3. Verify data was ingested: `ls data/processed/docs.jsonl`
4. Verify indexes were built: `ls data/index/`

**Solution**:
```bash
python -m backend.app.ingest
python -m backend.app.index
```

### Error: "Cannot find module"

**Cause**: Dependencies not installed.

**Solution**:
```bash
pip install -r backend/requirements.txt
cd frontend/Hybrid-Search
npm install
```

## Frontend Issues

### Page shows "awaiting query" but nothing happens

**Cause**: Backend not responding or CORS issue.

**Check**:
```bash
curl http://localhost:8000/health
```

**Solution**: Restart backend

### Results show but scores are NaN

**Cause**: Normalization issue in hybrid scoring.

**Solution**: Rebuild indexes
```bash
rm -rf data/index
python -m backend.app.index
```

### Frontend won't load

**Cause**: Vite dev server not running.

**Solution**:
```bash
cd frontend/Hybrid-Search
npm run dev
```

## Backend Issues

### "Port 8000 already in use"

**Solution**:
```bash
# Linux/macOS
lsof -i :8000
kill -9 <PID>

# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### "ModuleNotFoundError"

**Solution**:
```bash
pip install -r backend/requirements.txt
```

### Tests failing

**Solution**:
```bash
cd backend
pytest -v --tb=short
```

## Data Issues

### "No documents found"

**Cause**: Data not ingested.

**Solution**:
```bash
python -m backend.app.ingest
```

### "Index not found"

**Cause**: Indexes not built.

**Solution**:
```bash
python -m backend.app.index
```

## Performance Issues

### Search is slow

**Cause**: Large corpus or slow machine.

**Solution**:
- Reduce top_k value
- Use higher alpha (0.7-0.9) for faster keyword search
- Check system resources

### High latency

**Check**: KPI page for latency metrics

**Solution**:
- Reduce number of documents
- Use smaller embedding model
- Increase system resources

## Database Issues

### "Database locked"

**Cause**: Multiple processes accessing SQLite.

**Solution**:
```bash
rm data/metrics/queries.db
```

### "Schema mismatch"

**Cause**: Database schema changed.

**Solution**:
```bash
rm data/metrics/queries.db
```

## Quick Diagnostics

Run this to check system status:

```bash
# Check backend
curl http://localhost:8000/health

# Check data
ls -la data/processed/docs.jsonl
ls -la data/index/

# Check frontend
curl http://localhost:5173

# Check ports
lsof -i :8000  # Backend
lsof -i :5173  # Frontend
```

## Reset Everything

If nothing works, reset:

```bash
# Remove generated files
rm -rf .venv
rm -rf frontend/Hybrid-Search/node_modules
rm -rf data/processed
rm -rf data/index
rm -rf data/metrics

# Reinstall
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt

cd frontend/Hybrid-Search
npm install
cd ../..

# Rebuild
python -m backend.app.ingest
python -m backend.app.index

# Start
cd backend
python -m uvicorn app.main:app
```

## Getting Help

1. Check browser console (F12)
2. Check backend terminal output
3. Read error message carefully
4. Check this guide
5. Check README.md
