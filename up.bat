@echo off
echo 🚀 Starting Hybrid Search System...

REM Create virtual environment if it doesn't exist
if not exist ".venv" (
    echo 📦 Creating virtual environment...
    python -m venv .venv
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call .venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
python -m pip install --upgrade pip -q
pip install -r backend\requirements.txt -q

REM Check if data needs to be ingested
if not exist "data\processed\docs.jsonl" (
    echo 📄 Running data ingestion...
    python -m backend.app.ingest
) else (
    echo ✅ Data already processed
)

REM Check if indexes need to be built
if not exist "data\index\metadata.json" (
    echo 🔨 Building search indexes...
    cd backend
    python -m app.index
    cd ..
) else (
    echo ✅ Indexes already built
)

REM Start backend API
echo 🌐 Starting backend API on http://localhost:8000...
start /B python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000

REM Wait for backend to be ready
echo ⏳ Waiting for backend to start...
timeout /t 5 /nobreak >nul

REM Check if frontend dependencies are installed
if not exist "frontend\Hybrid-Search\node_modules" (
    echo 📦 Installing frontend dependencies...
    cd frontend\Hybrid-Search
    call npm install
    cd ..\..
)

REM Start frontend
echo 🎨 Starting frontend on http://localhost:5173...
cd frontend\Hybrid-Search
start /B npm run dev
cd ..\..

echo.
echo ✅ System is running!
echo.
echo 📍 Backend API:  http://localhost:8000
echo 📍 API Docs:     http://localhost:8000/docs
echo 📍 Frontend UI:  http://localhost:5173
echo.
echo Press Ctrl+C to stop all services
echo.

pause

