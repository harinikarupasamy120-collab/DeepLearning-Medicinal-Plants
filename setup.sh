#!/bin/bash

# 🌿 PlantMed - Automated Setup Script
# This script will set up the PlantMed application after cloning

echo "🌿 Setting up PlantMed - AI Medicinal Plant Identifier..."
echo "=================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "❌ Error: Python is not installed. Please install Python 3.7+ and try again."
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

echo "✅ Python found: $($PYTHON_CMD --version)"

# Check if pip is available
if ! command -v pip3 &> /dev/null; then
    if ! command -v pip &> /dev/null; then
        echo "❌ Error: pip is not installed. Please install pip and try again."
        exit 1
    else
        PIP_CMD="pip"
    fi
else
    PIP_CMD="pip3"
fi

echo "✅ pip found"

# Create virtual environment (optional but recommended)
echo "🔄 Creating virtual environment..."
$PYTHON_CMD -m venv venv

# Activate virtual environment
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    # Windows (Git Bash)
    source venv/Scripts/activate
else
    # Unix/Linux/macOS
    source venv/bin/activate
fi

echo "✅ Virtual environment activated"

# Install requirements
echo "📦 Installing dependencies..."
$PIP_CMD install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Error installing dependencies. Please check your internet connection and try again."
    exit 1
fi

# Create .env file from .env.example
if [ ! -f .env ]; then
    echo "🔑 Creating .env file for local development..."
    cp .env.example .env
    echo "✅ .env file created from .env.example"
else
    echo "⚠️  .env file already exists, skipping creation"
fi

# Create Streamlit secrets template
if [ ! -f .streamlit/secrets.toml ]; then
    echo "🔧 Creating Streamlit secrets template..."
    mkdir -p .streamlit
    cp .streamlit/secrets.toml.example .streamlit/secrets.toml
    echo "✅ Streamlit secrets template created"
else
    echo "⚠️  Streamlit secrets file already exists"
fi

echo ""
echo "🎉 Setup completed successfully!"
echo "=================================================="
echo ""
echo "📝 Next steps:"
echo ""
echo "FOR LOCAL DEVELOPMENT:"
echo "1. Edit the .env file and add your Google Gemini API key:"
echo "   Get your API key from: https://makersuite.google.com/app/apikey"
echo ""
echo "FOR STREAMLIT CLOUD DEPLOYMENT:"
echo "1. Add GENAI_API_KEY to your Streamlit Cloud secrets"
echo "   Or edit .streamlit/secrets.toml for local testing"
echo ""
echo "TO RUN THE APP:"
echo "2. Run the application:"
echo "   streamlit run app.py"
echo ""
echo "3. Open your browser and go to: http://localhost:8501"
echo ""
echo "🚀 Starting the application now..."
echo ""

# Check if API key is configured
if grep -q "your_gemini_api_key_here" .env 2>/dev/null; then
    echo "⚠️  Please configure your API key in .env file first!"
    echo "Edit .env and replace 'your_gemini_api_key_here' with your actual API key"
    echo "Then run: streamlit run app.py"
    echo ""
    echo "🌿 Setup completed! Configure your API key and run the app."
    exit 0
fi

# Run the Streamlit app
echo "🚀 Starting PlantMed application..."
streamlit run app.py