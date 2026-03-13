# Submission Guide - Step by Step

Follow these steps exactly to prepare and submit your project.

---

## STEP 1: Clean Up Your Repository

### What to do:
Delete all temporary/helper files that aren't part of the actual project.

### Where to click:
1. Open File Explorer
2. Navigate to: `C:\Users\jhajh\OneDrive\Desktop\Hybrid search`
3. Delete these files (they're just for development):
   - `BACKEND_STARTUP.md`
   - `COMPLETE_STARTUP.md`
   - `ERROR_FIXES.md`
   - `FILES_CREATED.md`
   - `FINAL_STATUS.md`
   - `GETTING_STARTED.md`
   - `IMPLEMENTATION_SUMMARY.md`
   - `PATH_FIXES_SUMMARY.md`
   - `QUICK_REFERENCE.md`
   - `READY_TO_RUN.md`
   - `START_HERE.md`
   - `STARTUP_GUIDE.md`
   - `SYSTEM_STATUS.md`
   - `TROUBLESHOOTING.md`
   - `TSCONFIG_FIX.md`
   - `VERIFICATION_CHECKLIST.md`
   - `FINAL_FIXES_APPLIED.md`
   - `run_ingest.py`
   - `run_index.py`
   - `run_eval.py`

### How to delete:
- Right-click on file → Delete
- Or select file → Press Delete key

---

## STEP 2: Verify Your README.md

### What to do:
Make sure README.md has all required information.

### Where to click:
1. In VS Code, open: `README.md`
2. Check it contains:
   - Project description
   - How to run (./up.sh)
   - How to run tests (pytest)
   - How to run evaluation
   - Tech stack
   - Architecture overview

### If missing, add this to README.md:

```markdown
# Hybrid Search + KPI Dashboard System

A production-ready hybrid search engine combining BM25 (lexical) and semantic vector search with a comprehensive KPI dashboard.

## Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+

### Run Everything

**Windows:**
```bash
up.bat
```

**Linux/macOS:**
```bash
./up.sh
```

Access:
- Frontend: http://localhost:5173
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Running Tests

```bash
cd backend
pytest
```

## Running Evaluation

```bash
python -m backend.app.eval --alpha 0.5
```

## Tech Stack

Backend: FastAPI, rank-bm25, sentence-transformers, faiss-cpu, SQLite
Frontend: React, Vite, TypeScript, Recharts

## Architecture

See docs/architecture.md for detailed system design.
```

---

## STEP 3: Verify Documentation Files

### What to do:
Make sure you have these documentation files:

### Where to click:
1. In VS Code, open folder: `docs/`
2. Verify these files exist:
   - `architecture.md` ✅
   - `decision_log.md` ✅
   - `codex_log.md` ✅
   - `break_fix_log.md` ✅

If any are missing, they're already created. Just verify they're there.

---

## STEP 4: Verify Project Structure

### What to do:
Make sure all required folders and files exist.

### Where to click:
1. Open File Explorer
2. Navigate to: `C:\Users\jhajh\OneDrive\Desktop\Hybrid search`
3. Verify you see these folders:
   - `backend/` ✅
   - `frontend/` ✅
   - `data/` ✅
   - `docs/` ✅

4. Verify you see these files:
   - `README.md` ✅
   - `requirements.txt` ✅
   - `up.sh` ✅
   - `down.sh` ✅

---

## STEP 5: Test Everything Works

### What to do:
Run the entire system to make sure it works before submitting.

### Where to click:

#### Part A: Open PowerShell
1. Press `Windows Key + R`
2. Type: `powershell`
3. Press Enter

#### Part B: Navigate to project
```powershell
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search"
```

#### Part C: Activate virtual environment
```powershell
.venv\Scripts\activate
```

You should see `(.venv)` at the start of the line.

#### Part D: Test ingest
```powershell
python run_ingest.py
```

Expected output:
```
✅ Documents processed: 305
```

#### Part E: Test index
```powershell
python run_index.py
```

Expected output:
```
Building indexes for 305 documents...
✅ Indexes built and saved to data/index/
```

#### Part F: Test backend
```powershell
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

Keep this running. Open a NEW PowerShell window.

#### Part G: Test frontend (in NEW PowerShell)
```powershell
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search\frontend\Hybrid-Search"
npm run dev
```

Expected output:
```
Local: http://localhost:5173/
```

#### Part H: Test in browser
1. Open Chrome or Firefox
2. Go to: `http://localhost:5173`
3. You should see the search interface
4. Try searching for "machine learning"
5. You should see results

#### Part I: Test evaluation
Open a THIRD PowerShell window:
```powershell
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search"
.venv\Scripts\activate
python run_eval.py --alpha 0.5
```

Expected output:
```
Evaluation Results (alpha=0.5):
  nDCG@10:   0.xxxx
  Recall@10: 0.xxxx
  MRR:       0.xxxx
✅ Results saved to data/metrics/experiments.csv
```

#### Part J: Test unit tests
Open a FOURTH PowerShell window:
```powershell
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search"
.venv\Scripts\activate
cd backend
pytest
```

Expected output:
```
test_normalize_empty PASSED
test_normalize_equal_values PASSED
...
====== X passed in Y.XXs ======
```

---

## STEP 6: Create Git Repository

### What to do:
Initialize git and make commits.

### Where to click:

#### Part A: Initialize git
```powershell
cd "C:\Users\jhajh\OneDrive\Desktop\Hybrid search"
git init
```

#### Part B: Add all files
```powershell
git add .
```

#### Part C: Create first commit
```powershell
git commit -m "Initial commit: hybrid search system with dashboard"
```

#### Part D: View commits
```powershell
git log --oneline
```

You should see at least 1 commit.

---

## STEP 7: Create GitHub Repository

### What to do:
Upload your code to GitHub.

### Where to click:

#### Part A: Go to GitHub
1. Open browser
2. Go to: `https://github.com`
3. Sign in (or create account if needed)

#### Part B: Create new repository
1. Click `+` icon (top right)
2. Click `New repository`
3. Fill in:
   - Repository name: `hybrid-search`
   - Description: `Hybrid search engine with KPI dashboard`
   - Public (so company can see it)
4. Click `Create repository`

#### Part C: Push code to GitHub
Copy the commands GitHub shows you. They look like:
```powershell
git remote add origin https://github.com/YOUR_USERNAME/hybrid-search.git
git branch -M main
git push -u origin main
```

Paste these in PowerShell and press Enter.

#### Part D: Verify on GitHub
1. Refresh GitHub page
2. You should see all your files

---

## STEP 8: Create Screen Recording

### What to do:
Record a 5-8 minute video showing the system working.

### Where to click:

#### Part A: Start recording
1. Press `Windows Key + G` (opens Game Bar)
2. Click `Start recording` (or press `Windows Key + Alt + R`)

#### Part B: Show up.sh working
1. Open PowerShell
2. Run: `up.sh` or `.\up.sh`
3. Show it starting backend and frontend
4. Show URLs printed

#### Part C: Show search working
1. Open browser to `http://localhost:5173`
2. Search for "machine learning"
3. Show results with scores
4. Try another search

#### Part D: Show dashboard
1. Click "KPI" in sidebar
2. Show metrics and charts
3. Click "Eval" in sidebar
4. Show evaluation results

#### Part E: Show tests
1. Open PowerShell
2. Run: `pytest backend/tests/`
3. Show tests passing

#### Part F: Stop recording
1. Press `Windows Key + Alt + R` again
2. Video saved to: `C:\Users\jhajh\Videos\Captures\`

---

## STEP 9: Prepare Submission Package

### What to do:
Create a folder with everything needed for submission.

### Where to click:

#### Part A: Create submission folder
1. Open File Explorer
2. Go to Desktop
3. Create new folder: `Hybrid-Search-Submission`

#### Part B: Copy project
1. Copy entire `Hybrid search` folder
2. Paste into `Hybrid-Search-Submission`

#### Part C: Add video
1. Copy your screen recording
2. Paste into `Hybrid-Search-Submission`
3. Rename to: `demo.mp4`

#### Part D: Add notes
1. Create file: `SUBMISSION_NOTES.txt`
2. Add:
```
Hybrid Search + KPI Dashboard System

How to run:
1. cd Hybrid\ search
2. ./up.sh (Linux/Mac) or up.bat (Windows)
3. Open http://localhost:5173

How to test:
1. cd backend
2. pytest

How to evaluate:
1. python run_eval.py --alpha 0.5

See README.md for full details.
```

---

## STEP 10: Submit to Company

### What to do:
Send your project to the company.

### Where to click:

#### Option A: GitHub Link (Recommended)
1. Go to your GitHub repository
2. Copy the URL: `https://github.com/YOUR_USERNAME/hybrid-search`
3. Send to company in email

#### Option B: Zip File
1. Right-click `Hybrid-Search-Submission` folder
2. Click `Send to` → `Compressed (zipped) folder`
3. Attach to email and send

#### Option C: Both
Send both GitHub link AND zip file for redundancy.

---

## STEP 11: Follow Up

### What to do:
After submitting, follow up professionally.

### Email template:
```
Subject: Hybrid Search System - Assignment Submission

Dear [Company Name],

I have completed the Hybrid Search + KPI Dashboard assignment.

GitHub Repository: https://github.com/YOUR_USERNAME/hybrid-search

The system includes:
- Hybrid search (BM25 + semantic)
- FastAPI backend
- React dashboard
- Evaluation harness
- Unit tests
- Full documentation

To run:
1. Clone repository
2. Run ./up.sh
3. Open http://localhost:5173

All requirements from the assignment have been implemented.

Best regards,
[Your Name]
```

---

## CHECKLIST - Before Submitting

- [ ] Deleted all temporary files
- [ ] README.md is complete
- [ ] docs/ folder has all 4 files
- [ ] Project structure verified
- [ ] Tested ingest (305 documents)
- [ ] Tested index building
- [ ] Tested backend (port 8000)
- [ ] Tested frontend (port 5173)
- [ ] Tested search functionality
- [ ] Tested evaluation
- [ ] Tested unit tests (all passing)
- [ ] Git repository created
- [ ] Code pushed to GitHub
- [ ] Screen recording created (5-8 min)
- [ ] Submission package prepared
- [ ] Email sent to company

---

## TROUBLESHOOTING

### If something doesn't work:

1. **Backend won't start**
   - Make sure port 8000 is free
   - Run: `netstat -ano | findstr :8000`
   - If in use, kill it: `taskkill /PID <PID> /F`

2. **Frontend won't start**
   - Make sure port 5173 is free
   - Delete node_modules: `Remove-Item -Recurse -Force node_modules`
   - Reinstall: `npm install`

3. **Tests fail**
   - Make sure virtual environment is activated
   - Run: `.venv\Scripts\activate`
   - Then: `pytest backend/tests/`

4. **Search returns no results**
   - Make sure you ran ingest and index
   - Check data/processed/docs.jsonl exists
   - Check data/index/ folder has files

---

## DONE! 🎉

You're ready to submit. Good luck!
