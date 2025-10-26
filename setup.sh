#!/bin/bash

# Setup script for Polymarket Natural Language Betting Bot

echo "=========================================="
echo "Polymarket NL Betting Bot - Setup"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Found Python $python_version"

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo ""
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✓ Created .env file"
    echo ""
    echo "⚠️  Please edit .env and add your API keys:"
    echo "   - ANTHROPIC_API_KEY"
    echo "   - POLYMARKET_PRIVATE_KEY (optional for dry-run)"
    echo "   - POLYMARKET_FUNDER_ADDRESS (optional for dry-run)"
else
    echo ""
    echo "✓ .env file already exists"
fi

echo ""
echo "=========================================="
echo "Setup complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Edit .env and add your API keys"
echo "2. Activate the virtual environment:"
echo "   source venv/bin/activate"
echo "3. Run the bot:"
echo "   cd src && python main.py"
echo ""
echo "For dry-run mode (no trades), just set ANTHROPIC_API_KEY"
echo ""
