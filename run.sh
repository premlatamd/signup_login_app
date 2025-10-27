#!/bin/bash

# SecureAuth - Quick Start Script

echo "========================================="
echo "  SecureAuth - Starting Application"
echo "========================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Run the application
echo "========================================="
echo "  Starting Flask Application"
echo "========================================="
echo ""
echo "Application will be available at:"
echo "  http://127.0.0.1:5000"
echo ""
echo "Press CTRL+C to stop the server"
echo ""

python app.py

