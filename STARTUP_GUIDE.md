# Startup Guide - Fix Frontend Errors

If you see red error messages in the frontend, it means the backend isn't running. Follow these steps:

## Quick Fix

### Option 1: Use the Startup Script (Recommended)

**Windows:**
```bash
up.bat
```

**Linux/macOS:**
```bash
./up.sh
```

This will automatically:
- Create virtual environment
- Install dependencies
- Ingest data
- Build indexes
- Start backend on port 8000
- Start frontend on port 5173

### Option 2: Manual Startup

**Terminal 1 - Backend:**
```bash
# Navigate to project root
cd /path/to/hybrid-search

# Create virtual environment (first time only)
python -m venv .venv

# Activate virtual environment
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows

# Install dependencies (first time only)
pip install -r backend/requirements.txt

# Ingest data (first time only)
python -m backend.app.ingest

# Build indexes (first time only)
python -m backend.app.index

# Start backend
cd backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
# Navigate to frontend
cd frontend/Hybrid-Search

# Install dependencies (first time only)
npm install

# Start frontend
npm run dev
```

## Verify Backend is Running

Open in browser:
```
http://localhost:8000/health
```

You should see:
```json
{
  "status": "ok",
  "version": "1.0.0",
  "commit": "...",
  "searcher_ready": true
}
```

## Verify Frontend is Running

Open in browser:
```
http://localhost:5173
```

You should see the search interface without red errors.

## Common Issues

### "Backend not running" Error
- Make sure backend terminal shows: `Uvicorn running on http://0.0.0.0:8000`
- Check port 8000 is not in use: `lsof -i :8000` (Linux/macOS)
- Try restarting backend

### "Cannot find module" Error
- Make sure you're in the right directory
- Run: `pip install -r backend/requirements.txt`
- Run: `npm install` in frontend/Hybrid-Search

### Port Already in Use
```bash
# Find process on port 8000
lsof -i :8000  # Linux/macOS
netstat -ano | findstr :8000  # Windows

# Kill it
kill -9 <PID>
```

### Frontend Still Shows Errors
- Check browser console (F12)
- Check backend is running: http://localhost:8000/health
- Try refreshing the page (Ctrl+R or Cmd+R)
- Clear browser cache

## What Should Happen

1. **Backend starts** → Shows "Uvicorn running on http://0.0.0.0:8000"
2. **Frontend starts** → Shows "VITE v5.x.x ready in xxx ms"
3. **Open frontend** → http://localhost:5173
4. **No red errors** → Backend is connected
5. **Try a search** → Type "machine learning" and click SEARCH

## Troubleshooting Checklist

- [ ] Backend terminal shows "Uvicorn running"
- [ ] Frontend terminal shows "ready in xxx ms"
- [ ] http://localhost:8000/health returns JSON
- [ ] http://localhost:5173 loads without errors
- [ ] No red error messages in frontend
- [ ] Can type in search box
- [ ] Can click SEARCH button

## Still Having Issues?

1. **Check logs**: Look at backend terminal for error messages
2. **Check browser console**: Press F12 and check Console tab
3. **Restart everything**: Kill both terminals and start fresh
4. **Check ports**: Make sure 8000 and 5173 are free
5. **Reinstall**: Delete .venv and node_modules, then reinstall

## Next Steps

Once backend and frontend are running:

1. Go to http://localhost:5173
2. Type a search query (e.g., "machine learning")
3. Click SEARCH
4. See results with score breakdown
5. Explore KPI, Eval, and Debug pages

## Need Help?

- Read `README.md` for full documentation
- Check `QUICK_REFERENCE.md` for common commands
- See `GETTING_STARTED.md` for 5-minute guide
