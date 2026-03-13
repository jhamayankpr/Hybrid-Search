# Quick Reference Guide

## 🚀 Start the System

**Windows:**
```bash
up.bat
```

**Linux/macOS:**
```bash
./up.sh
```

Then open:
- Frontend: http://localhost:5173
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## 🧪 Run Tests

```bash
cd backend
pytest -v
```

## 📊 Run Evaluation

```bash
# Single run
python -m backend.app.eval --alpha 0.5

# Multiple experiments
for alpha in 0.3 0.5 0.7 0.9; do
    python -m backend.app.eval --alpha $alpha --notes "Alpha=$alpha"
done

# View results
cat data/metrics/experiments.csv
```

## 🔧 Manual Commands

### Ingest Data
```bash
python -m backend.app.ingest
```

### Build Indexes
```bash
python -m backend.app.index
```

### Start Backend Only
```bash
cd backend
uvicorn app.main:app --reload
```

### Start Frontend Only
```bash
cd frontend/Hybrid-Search
npm run dev
```

## 📡 API Endpoints

### Health Check
```bash
curl http://localhost:8000/health
```

### Search
```bash
curl -X POST http://localhost:8000/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "machine learning",
    "top_k": 10,
    "alpha": 0.5
  }'
```

### Metrics
```bash
curl http://localhost:8000/metrics
```

### Logs
```bash
curl http://localhost:8000/logs?limit=50
```

## 📁 Key Files

| File | Purpose |
|------|---------|
| `backend/app/main.py` | FastAPI application |
| `backend/app/search/hybrid.py` | Hybrid scoring logic |
| `backend/app/db.py` | SQLite logging |
| `backend/app/eval.py` | Evaluation metrics |
| `frontend/Hybrid-Search/src/pages/SearchPage.tsx` | Search UI |
| `frontend/Hybrid-Search/src/api/search.ts` | API client |
| `data/raw/` | Source documents |
| `data/processed/docs.jsonl` | Processed corpus |
| `data/eval/queries.jsonl` | Test queries |
| `data/eval/qrels.json` | Relevance judgments |
| `data/metrics/experiments.csv` | Experiment results |

## 🔍 Hybrid Scoring Formula

```
hybrid_score = alpha * norm_bm25 + (1 - alpha) * norm_vector

Where:
- alpha ∈ [0.0, 1.0]
- norm_bm25 = (bm25_score - min) / (max - min)
- norm_vector = (vector_score - min) / (max - min)
- Normalization is per-result-set (not global)
```

## 📊 Evaluation Metrics

- **nDCG@10**: Normalized Discounted Cumulative Gain at rank 10
- **Recall@10**: Fraction of relevant docs in top 10
- **MRR**: Mean Reciprocal Rank (position of first relevant doc)

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find process on port 8000
lsof -i :8000  # Linux/macOS
netstat -ano | findstr :8000  # Windows

# Kill it
kill -9 <PID>
```

### Indexes Not Building
```bash
rm -rf data/index
python -m backend.app.index
```

### Frontend Not Connecting
- Check backend is running: http://localhost:8000/health
- Check CORS is enabled (it is by default)
- Check browser console for errors

### Tests Failing
```bash
cd backend
pytest -v --tb=short
```

## 📈 Performance Tips

- **Increase alpha** (0.7-0.9) for keyword-heavy queries
- **Decrease alpha** (0.3-0.5) for semantic/conceptual queries
- **Adjust top_k** based on latency requirements
- **Monitor /metrics** for performance trends

## 🎯 Common Workflows

### Tune Hybrid Scoring
```bash
# Test different alpha values
for alpha in 0.1 0.3 0.5 0.7 0.9; do
    python -m backend.app.eval --alpha $alpha
done

# View results
cat data/metrics/experiments.csv
```

### Add New Documents
```bash
# 1. Add .txt or .md files to data/raw/
# 2. Run ingestion
python -m backend.app.ingest

# 3. Rebuild indexes
python -m backend.app.index

# 4. Restart backend
```

### Debug a Query
```bash
# 1. Search in UI at http://localhost:5173
# 2. Check logs in Debug page
# 3. View raw logs
curl http://localhost:8000/logs | jq .
```

## 📚 Documentation

- `README.md` - Full documentation
- `docs/architecture.md` - System design
- `docs/decision_log.md` - Design decisions
- `docs/codex_log.md` - AI usage log
- `docs/break_fix_log.md` - Error scenarios
- `IMPLEMENTATION_SUMMARY.md` - What was built

## 🔗 Links

- Frontend: http://localhost:5173
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Health: http://localhost:8000/health
- Metrics: http://localhost:8000/metrics
