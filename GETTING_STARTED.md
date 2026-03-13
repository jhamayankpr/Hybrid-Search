# Getting Started Guide

Welcome! This guide will get you up and running in 5 minutes.

## Prerequisites

- Python 3.11 or higher
- Node.js 18 or higher
- Git
- 2GB free disk space

## Step 1: Clone/Extract Repository

```bash
cd /path/to/hybrid-search
```

## Step 2: Run the Startup Script

### Windows
```bash
up.bat
```

### Linux/macOS
```bash
./up.sh
```

The script will:
1. Create a Python virtual environment
2. Install all dependencies
3. Download and process sample data (305 documents)
4. Build search indexes (BM25 + FAISS)
5. Start the backend API (port 8000)
6. Start the frontend UI (port 5173)

**Wait for the message: "✅ System is running!"**

## Step 3: Open the Application

Open your browser and go to:
- **Frontend**: http://localhost:5173
- **API Docs**: http://localhost:8000/docs

## Step 4: Try a Search

1. Go to the Search page (http://localhost:5173)
2. Type a query: `machine learning`
3. Click SEARCH
4. See results with score breakdown:
   - **hybrid**: Combined score
   - **bm25**: Keyword matching score
   - **vector**: Semantic similarity score

## Step 5: Explore the Dashboard

### KPI Page
- View latency metrics (p50, p95)
- See request volume
- Check top queries
- Find zero-result queries

### Eval Page
- View experiment results
- See nDCG@10 trends
- Track different alpha values

### Debug Page
- View structured error logs
- Filter by severity
- See request IDs and latency

## Common Tasks

### Run Tests
```bash
cd backend
pytest -v
```

### Run Evaluation
```bash
python -m backend.app.eval --alpha 0.5 --notes "Baseline"
```

### View Experiment Results
```bash
cat data/metrics/experiments.csv
```

### Stop the System
```bash
# Press Ctrl+C in the terminal
# Or run:
./down.sh  # Linux/macOS
```

## Understanding the System

### How Hybrid Search Works

1. **User enters query** → "machine learning"
2. **BM25 search** → Finds documents with matching keywords
3. **Vector search** → Finds semantically similar documents
4. **Hybrid scoring** → Combines both using alpha parameter
   - alpha=1.0: Pure keyword search
   - alpha=0.5: Balanced (recommended)
   - alpha=0.0: Pure semantic search
5. **Results returned** → With score breakdown

### Alpha Parameter

The `alpha` slider controls the balance:
- **Move left (0.0)**: More semantic, less keyword-based
- **Move right (1.0)**: More keyword-based, less semantic

Try different values to see how results change!

## Troubleshooting

### "Port 8000 already in use"
```bash
# Find and kill the process
lsof -i :8000  # Linux/macOS
netstat -ano | findstr :8000  # Windows
kill -9 <PID>
```

### "Module not found" error
```bash
# Ensure you're in the right directory
cd /path/to/hybrid-search

# Reinstall dependencies
pip install -r backend/requirements.txt
```

### Frontend not connecting to API
- Check backend is running: http://localhost:8000/health
- Check browser console for errors (F12)
- Try refreshing the page

### Tests failing
```bash
cd backend
pytest -v --tb=short
```

## Next Steps

1. **Explore the code**: Check `backend/app/main.py` for the API
2. **Read the docs**: See `README.md` for full documentation
3. **Run experiments**: Try different alpha values and track results
4. **Add data**: Put .txt or .md files in `data/raw/` and re-run ingest
5. **Customize**: Modify the search logic in `backend/app/search/`

## API Quick Reference

### Search
```bash
curl -X POST http://localhost:8000/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "your query here",
    "top_k": 10,
    "alpha": 0.5
  }'
```

### Metrics
```bash
curl http://localhost:8000/metrics
```

### Health
```bash
curl http://localhost:8000/health
```

## File Structure

```
hybrid-search/
├── backend/              # Python FastAPI backend
├── frontend/             # React + Vite frontend
├── data/
│   ├── raw/             # Source documents
│   ├── processed/       # Processed JSONL
│   ├── index/           # Search indexes
│   ├── eval/            # Test queries
│   └── metrics/         # Results
├── docs/                # Documentation
├── up.sh / up.bat       # Startup scripts
└── README.md            # Full documentation
```

## Key Concepts

### BM25 (Keyword Search)
- Matches exact words in documents
- Good for specific queries
- Fast and deterministic

### Vector Search (Semantic)
- Finds conceptually similar documents
- Good for fuzzy/conceptual queries
- Uses embeddings (384-dimensional)

### Hybrid Scoring
- Combines both approaches
- Normalizes scores to [0, 1]
- Configurable weighting with alpha

### Evaluation Metrics
- **nDCG@10**: How well ranked are relevant docs?
- **Recall@10**: What fraction of relevant docs are found?
- **MRR**: How soon is the first relevant doc?

## Performance Tips

- **For keyword queries**: Increase alpha (0.7-0.9)
- **For conceptual queries**: Decrease alpha (0.3-0.5)
- **For balanced**: Use alpha=0.5
- **Monitor latency**: Check KPI page for performance

## Support

- Check `README.md` for full documentation
- See `QUICK_REFERENCE.md` for common commands
- Review `docs/architecture.md` for system design
- Check `docs/decision_log.md` for design rationale

## What's Next?

1. ✅ System is running
2. ✅ Try a search
3. ✅ Explore the dashboard
4. ✅ Run tests
5. ✅ Run evaluation
6. ✅ Read the documentation
7. ✅ Customize and extend

**Happy searching! 🚀**
