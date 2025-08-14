#!/bin/bash

echo "🚀 Starting URL Shortener..."

if command -v docker-compose &> /dev/null; then
    echo "📦 Using Docker Compose..."
    docker-compose up --build
elif command -v docker &> /dev/null && docker compose version &> /dev/null; then
    echo "📦 Using Docker Compose (v2)..."
    docker compose up --build
elif command -v python3 &> /dev/null; then
    echo "🐍 Using Python..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python manage.py migrate
    echo "✅ Server starting at http://127.0.0.1:8000"
    python manage.py runserver
else
    echo "❌ Neither Docker nor Python3 found. Please install one of them."
    exit 1
fi