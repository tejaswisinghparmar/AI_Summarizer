#!/bin/bash

# AI Academic Copilot - Quick Start Script
# This script sets up and runs both frontend and backend servers

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║                                                                ║"
echo "║   🎓 AI ACADEMIC COPILOT - QUICK START                       ║"
echo "║                                                                ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Get the script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Check if venv exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found at .venv"
    echo "Please create it first:"
    echo "  python3 -m venv .venv"
    echo "  source .venv/bin/activate"
    echo "  pip install -r backend/requirements.txt"
    exit 1
fi

echo "✅ Virtual environment found"
echo ""

# Check if index.html exists
if [ ! -f "frontend/index.html" ]; then
    echo "❌ Frontend not found at frontend/index.html"
    exit 1
fi

echo "✅ Frontend found"
echo ""

# Activate virtual environment
echo "📦 Activating virtual environment..."
source .venv/bin/activate
echo "✅ Virtual environment activated"
echo ""

# Check if servers are already running
echo "🔍 Checking for running servers..."
if lsof -Pi :8000 -sTCP:LISTEN -t >/dev/null ; then
    echo "⚠️  Backend server already running on port 8000"
    BACKEND_RUNNING=true
else
    echo "✅ Port 8000 available"
    BACKEND_RUNNING=false
fi

if lsof -Pi :3000 -sTCP:LISTEN -t >/dev/null ; then
    echo "⚠️  Frontend server already running on port 3000"
    FRONTEND_RUNNING=true
else
    echo "✅ Port 3000 available"
    FRONTEND_RUNNING=false
fi
echo ""

# Start servers
if [ "$BACKEND_RUNNING" = false ]; then
    echo "🚀 Starting backend server on http://127.0.0.1:8000..."
    cd backend
    uvicorn app.main:app --host 127.0.0.1 --port 8000 > /tmp/copilot_backend.log 2>&1 &
    BACKEND_PID=$!
    echo "✅ Backend started (PID: $BACKEND_PID)"
    sleep 3
    cd ..
else
    echo "⏭️  Backend already running, skipping..."
fi
echo ""

if [ "$FRONTEND_RUNNING" = false ]; then
    echo "🚀 Starting frontend server on http://localhost:3000..."
    python3 serve_frontend.py > /tmp/copilot_frontend.log 2>&1 &
    FRONTEND_PID=$!
    echo "✅ Frontend started (PID: $FRONTEND_PID)"
else
    echo "⏭️  Frontend already running, skipping..."
fi
echo ""

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║                                                                ║"
echo "║   🎉 SERVERS RUNNING SUCCESSFULLY!                           ║"
echo "║                                                                ║"
echo "║   📱 Frontend:  http://localhost:3000                         ║"
echo "║   🔧 Backend:   http://127.0.0.1:8000                        ║"
echo "║   📚 Docs:      http://127.0.0.1:8000/docs                   ║"
echo "║                                                                ║"
echo "║   Press CTRL+C to stop servers                               ║"
echo "║                                                                ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Function to handle cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping servers..."
    [ -n "$BACKEND_PID" ] && kill $BACKEND_PID 2>/dev/null
    [ -n "$FRONTEND_PID" ] && kill $FRONTEND_PID 2>/dev/null
    echo "✅ Servers stopped"
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup SIGINT SIGTERM

# Wait for processes
if [ -n "$BACKEND_PID" ] || [ -n "$FRONTEND_PID" ]; then
    wait
fi
