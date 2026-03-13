# Quick Start - For Submission

## The Absolute Minimum You Need to Know

### Step 1: Test Everything Works (5 minutes)

Open PowerShell and run:

```powershell
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search"
.venv\Scripts\activate
python run_ingest.py
python run_index.py
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```

In a NEW PowerShell:
```powershell
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search\frontend\Hybrid-Search"
npm run dev
```

Open browser: `http://localhost:5173`

Search for something. If it works, continue.

### Step 2: Run Tests (2 minutes)

In a NEW PowerShell:
```powershell
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search"
.venv\Scripts\activate
cd backend
pytest
```

All tests should pass.

### Step 3: Create GitHub Repo (5 minutes)

```powershell
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search"
git init
git add .
git commit -m "Initial commit: hybrid search system"
```

Go to GitHub.com:
1. Click `+` → `New repository`
2. Name: `hybrid-search`
3. Public
4. Create

Copy the commands GitHub shows and paste in PowerShell.

### Step 4: Record Demo (10 minutes)

Press `Windows Key + G` to start recording.

Show:
1. Search page working
2. KPI dashboard
3. Evaluation results
4. Tests passing

Stop recording.

### Step 5: Submit

Send GitHub link to company:
```
https://github.com/YOUR_USERNAME/hybrid-search
```

---

## What You're Submitting

✅ Working hybrid search system
✅ React dashboard
✅ Unit tests
✅ Documentation
✅ Evaluation harness
✅ GitHub repository
✅ Screen recording

---

## That's It!

You're done. The company will:
1. Clone your GitHub repo
2. Run `./up.sh`
3. Test the system
4. Review your code

Everything is ready.
