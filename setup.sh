#!/bin/bash

# Setup script for Decentro Voice KYC Bot

echo "=========================================="
echo "  Decentro Voice KYC Bot - Setup"
echo "=========================================="

# Check Python version
echo ""
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "❌ Failed to create virtual environment"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    echo "Please check requirements.txt and try manual installation"
    exit 1
fi

# Make scripts executable
echo ""
echo "Making scripts executable..."
chmod +x voice_kyc_bot.py
chmod +x test_setup.py

# Run test
echo ""
echo "Running dependency tests..."
python test_setup.py

echo ""
echo "=========================================="
echo "✅ Setup Complete!"
echo "=========================================="
echo ""
echo "To run the bot:"
echo "  1. source venv/bin/activate"
echo "  2. python voice_kyc_bot.py"
echo ""
echo "To deactivate virtual environment:"
echo "  deactivate"
echo ""
