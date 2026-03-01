#!/bin/bash
set -e
echo "Setting up Computer Vision Project..."
python -m venv venv
source venv/Scripts/activate
pip install --upgrade pip
pip install -r requirements.txt
mkdir -p logs data
cp .env.example .env
echo "✅ Setup complete! Run: python run.py"
