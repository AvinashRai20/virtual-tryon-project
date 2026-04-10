#!/bin/bash
# Cloth Changer - Setup Script for Linux/Mac
# Virtual Try-On Application

echo ""
echo "╓════════════════════════════════════════╗"
echo "║     Cloth Changer - Virtual Try-On   ║"
echo "║     Linux/Mac Setup & Run Script       ║"
echo "╚════════════════════════════════════════╝"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    echo ""
    echo "Please install Python 3 using:"
    echo "  Ubuntu/Debian: sudo apt-get install python3 python3-pip"
    echo "  Mac: brew install python3"
    exit 1
fi

echo "✓ Python found"
python3 --version
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Install requirements
echo "Installing Python packages from requirements.txt..."
echo "(This may take a few minutes...)"
echo ""
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install requirements"
    exit 1
fi

echo ""
echo "✓ All packages installed successfully"
echo ""

# Create necessary directories
mkdir -p images/clothes
mkdir -p images/models
mkdir -p output
mkdir -p static

echo "✓ Directory structure ready"
echo ""

# Show information
echo "╔════════════════════════════════════════╗"
echo "║        Setup Complete!                ║"
echo "╚════════════════════════════════════════╝"
echo ""
echo "📁 Project Structure:"
echo ""
echo "images/clothes/     - Add cloth images here"
echo "images/models/      - Add model images here"
echo "output/             - Output images will be saved here"
echo ""
echo "🚀 To run the application:"
echo ""
echo "   Option 1: Run this script again (it will run the app)"
echo "   Option 2: Type: python app.py"
echo "   Option 3: Type: python3 app.py"
echo "   Option 4: Type: flask run"
echo ""
echo "🌐 After starting, open in browser:"
echo "   http://127.0.0.1:5000"
echo ""
echo "Press Enter to start the application..."
read

# Run the Flask application
echo ""
echo "Starting Cloth Changer application..."
echo ""
echo "🚀 Server running at http://127.0.0.1:5000"
echo ""
echo "Press CTRL+C to stop the server"
echo ""

python3 app.py
