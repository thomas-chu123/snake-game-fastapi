#!/bin/bash
# Snake Game Server Startup Script

echo "Starting FastAPI Snake Game Server..."
echo "Visit http://localhost:8000 to play the game"

# Install dependencies if not already installed
echo "Installing dependencies..."
pip install -r requirements.txt

# Run the server
echo "Starting server on http://localhost:8000"
exec python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload