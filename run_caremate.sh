#!/usr/bin/env bash
set -e

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
cd "$DIR"

# Detect Mac Wi-Fi IP address
MAC_IP=$(ipconfig getifaddr en0 2>/dev/null || ipconfig getifaddr en1 2>/dev/null || ifconfig | grep "inet " | grep -v 127.0.0.1 | awk '{print $2}' | head -n 1 || echo "127.0.0.1")

echo "========================================================"
echo "    CareMate AI — Adaptive Preventive Care Assistant    "
echo "========================================================"
echo "Detected Mac Local IP: $MAC_IP"

# Start backend
echo "[1/2] Starting FastAPI Backend on 0.0.0.0:8000..."
if [ -f "backend/venv/bin/uvicorn" ]; then
  PYTHONPATH=. backend/venv/bin/uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 &
else
  PYTHONPATH=. python3 -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 &
fi
BACKEND_PID=$!
sleep 3

# Start frontend
echo "[2/2] Starting Vite Frontend on 0.0.0.0:5173..."
cd frontend
npm run dev -- --host 0.0.0.0 --port 5173 &
FRONTEND_PID=$!

trap "echo 'Stopping CareMate AI...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit 0" INT TERM

echo ""
echo "========================================================"
echo " CareMate AI is LIVE!"
echo "========================================================"
echo ""
echo " Demo Login Credentials:"
echo "   Patient   → kalyani@caremate.demo  / Patient@123"
echo "   Caregiver → rajesh@caremate.demo  / Caregiver@123"
echo ""
echo " App URL (Mac):          http://127.0.0.1:5173"
echo " App URL (iPhone/LAN):   http://${MAC_IP}:5173"
echo " Backend Swagger Docs:   http://127.0.0.1:8000/docs"
echo ""
echo " DFU Deep CNN Model: backend/dfu_model.pth (96.14% test accuracy)"
echo "========================================================"
echo " Press Ctrl+C to stop both servers."
echo ""

wait
