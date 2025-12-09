#!/bin/bash
# Helper script to run the Kubeflow pipeline example

set -e  # Exit on error

echo "=========================================="
echo "Kubeflow Pipeline Runner"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python 3.8 or later."
    exit 1
fi

echo "✅ Python3 found: $(python3 --version)"
echo ""

# Create virtual environment if it doesn't exist
VENV_DIR="venv"
if [ ! -d "$VENV_DIR" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv $VENV_DIR
    echo "✅ Virtual environment created at ./$VENV_DIR"
else
    echo "✅ Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source $VENV_DIR/bin/activate
echo "✅ Virtual environment activated"
echo ""

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo ""

# Check if requirements are installed
echo "📦 Checking dependencies..."
if ! python -c "import kfp" 2>/dev/null; then
    echo "⚠️  Kubeflow Pipelines SDK not found."
    echo "📥 Installing dependencies from requirements.txt..."
    pip install -r requirements.txt
    echo "✅ Dependencies installed successfully!"
else
    echo "✅ Kubeflow Pipelines SDK already installed"
    echo "   Installed version: $(python -c 'import kfp; print(kfp.__version__)')"
fi
echo ""

# Check if Kubeflow is accessible
echo "🔍 Checking Kubeflow connectivity..."
if curl -s http://localhost:8080 > /dev/null 2>&1; then
    echo "✅ Kubeflow UI is accessible at http://localhost:8080"
else
    echo "⚠️  Warning: Cannot reach Kubeflow at http://localhost:8080"
    echo ""
    echo "💡 Make sure Kubeflow is running and port-forwarding is active:"
    echo "   kubectl port-forward -n kubeflow svc/ml-pipeline-ui 8080:80"
    echo ""
    echo "The script will continue and compile the pipeline."
    echo "You can upload the compiled YAML manually to Kubeflow UI."
fi
echo ""

# Run the pipeline
echo "🚀 Running pipeline script..."
echo "=========================================="
python simple_pipeline.py

echo ""
echo "=========================================="
echo "✅ Script execution completed!"
echo ""
echo "💡 To deactivate the virtual environment, run: deactivate"
echo "=========================================="
