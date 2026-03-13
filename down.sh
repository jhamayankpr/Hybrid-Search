#!/bin/bash

echo "🛑 Stopping Hybrid Search System..."

# Kill backend (uvicorn)
pkill -f "uvicorn app.main:app" && echo "✅ Backend stopped"

# Kill frontend (vite)
pkill -f "vite" && echo "✅ Frontend stopped"

echo "✅ All services stopped"
