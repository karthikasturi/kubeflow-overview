#!/bin/bash
# Quick setup script for Kubeflow overview project

set -e

echo "=========================================="
echo "Kubeflow Overview - Environment Setup"
echo "=========================================="
echo ""

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python 3.8 or later."
    exit 1
fi

PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo "✅ Python version: $PYTHON_VERSION"
echo ""

# Create virtual environment
VENV_DIR="venv"
if [ -d "$VENV_DIR" ]; then
    echo "⚠️  Virtual environment already exists at ./$VENV_DIR"
    read -p "   Do you want to recreate it? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "🗑️  Removing existing virtual environment..."
        rm -rf $VENV_DIR
    else
        echo "ℹ️  Using existing virtual environment"
    fi
fi

if [ ! -d "$VENV_DIR" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv $VENV_DIR
    echo "✅ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source $VENV_DIR/bin/activate
echo "✅ Virtual environment activated"
echo ""

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip --quiet
echo "✅ pip upgraded"
echo ""

# Install requirements
echo "📥 Installing Python dependencies..."
echo "   This may take a few minutes..."
pip install -r requirements.txt --quiet
echo "✅ Dependencies installed successfully!"
echo ""

# Verify installation
echo "🔍 Verifying installation..."
KFP_VERSION=$(python -c "import kfp; print(kfp.__version__)" 2>/dev/null)
if [ $? -eq 0 ]; then
    echo "✅ Kubeflow Pipelines SDK v${KFP_VERSION} installed"
else
    echo "❌ Failed to verify KFP installation"
    exit 1
fi
echo ""

# Check kubectl (optional)
if command -v kubectl &> /dev/null; then
    echo "✅ kubectl found: $(kubectl version --client --short 2>/dev/null | head -n1)"
else
    echo "⚠️  kubectl not found (optional, needed for Kubeflow installation)"
fi
echo ""

echo "=========================================="
echo "✅ Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Activate the virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Run the example pipeline:"
echo "   ./run_pipeline.sh"
echo "   or"
echo "   python simple_pipeline.py"
echo ""
echo "3. When done, deactivate:"
echo "   deactivate"
echo ""
echo "📚 For Kubeflow installation, see SETUP.md"
echo "=========================================="
