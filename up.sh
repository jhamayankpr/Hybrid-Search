#!/bin/bash

set -e

echo "🚀 Starting Hybrid Search System..."

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python -m venv .venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate || source .venv/Scripts/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r backend/requirements.txt

# Check if data needs to be ingested
if [ ! -f "data/processed/docs.jsonl" ]; then
    echo "📄 Running data ingestion..."
    python -m backend.app.ingest
else
    echo "✅ Data already processed"
fi

# Check if indexes need to be built
if [ ! -d "data/index" ] || [ ! -f "data/index/metadata.json" ]; then
    echo "🔨 Building search indexes..."
    python -m backend.app.index
else
    echo "✅ Indexes already built"
fi

# Start backend API
echo "🌐 Starting backend API on http://localhost:8000..."
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
cd ..

# Wait for backend to be ready
echo "⏳ Waiting for backend to start..."
sleep 3

# Check if frontend dependencies are installed
if [ ! -d "frontend/Hybrid-Search/node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    cd frontend/Hybrid-Search
    npm install
    cd ../..
fi

# Start frontend
echo "🎨 Starting frontend on http://localhost:5173..."
cd frontend/Hybrid-Search
npm run dev &
FRONTEND_PID=$!
cd ../..

echo ""
echo "✅ System is running!"
echo ""
echo "📍 Backend API:  http://localhost:8000"
echo "📍 API Docs:     http://localhost:8000/docs"
echo "📍 Frontend UI:  http://localhost:5173"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Wait for user interrupt
trap "echo '🛑 Stopping services...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT
wait
