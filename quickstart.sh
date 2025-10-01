#!/bin/bash

# Quantum AI Workshop - Quick Start Script
# PyCon Thailand 2025

echo "=================================="
echo "Quantum AI Workshop - Quick Start"
echo "=================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

if ! python3 -c 'import sys; assert sys.version_info >= (3,9)' 2>/dev/null; then
    echo "❌ Error: Python 3.9 or higher required"
    echo "   Please install Python 3.9+ and try again"
    exit 1
fi
echo "✅ Python version OK"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✅ Virtual environment activated"
echo ""

# Install dependencies
echo "Installing Python dependencies..."
cd python
pip install --upgrade pip -q
pip install -r requirements.txt -q
cd ..
echo "✅ Dependencies installed"
echo ""

# Verify installations
echo "Verifying installations..."
python3 << EOF
import sys
try:
    import pennylane as qml
    print(f"✅ PennyLane {qml.__version__}")
except ImportError:
    print("❌ PennyLane not installed")
    sys.exit(1)

try:
    import torch
    print(f"✅ PyTorch {torch.__version__}")
except ImportError:
    print("❌ PyTorch not installed")
    sys.exit(1)

try:
    import numpy as np
    print(f"✅ NumPy {np.__version__}")
except ImportError:
    print("❌ NumPy not installed")
    sys.exit(1)

try:
    import matplotlib
    print(f"✅ Matplotlib {matplotlib.__version__}")
except ImportError:
    print("❌ Matplotlib not installed")
    sys.exit(1)

print("")
print("🎉 All dependencies installed successfully!")
EOF

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Installation verification failed"
    exit 1
fi

echo ""
echo "=================================="
echo "Setup Complete! 🚀"
echo "=================================="
echo ""
echo "Next steps:"
echo "1. Activate virtual environment: source venv/bin/activate"
echo "2. Start Jupyter: cd notebooks && jupyter notebook"
echo "3. Or run Python scripts: cd python && python quantum_classifier.py"
echo ""
echo "Happy quantum computing! 🔬"
