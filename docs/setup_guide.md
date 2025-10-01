# Setup Guide for Quantum AI Workshop

Complete installation and setup instructions for all components of the workshop.

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Python Setup](#python-setup)
3. [C++ Setup (Optional)](#c-setup-optional)
4. [Rust Setup (Optional)](#rust-setup-optional)
5. [Jupyter Notebooks](#jupyter-notebooks)
6. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements
- **OS**: macOS, Linux, or Windows 10+
- **RAM**: 8GB (16GB recommended)
- **Storage**: 2GB free space
- **Python**: 3.9 or higher

### Recommended
- **RAM**: 16GB or more (for larger quantum simulations)
- **CPU**: Multi-core processor (for parallel benchmarks)
- **GPU**: Not required (quantum simulators use CPU)

---

## Python Setup

### 1. Check Python Version

```bash
python --version
# Should be 3.9 or higher
```

If you need to install/update Python:
- **macOS**: `brew install python@3.11`
- **Ubuntu/Debian**: `sudo apt install python3.11`
- **Windows**: Download from [python.org](https://www.python.org/downloads/)

### 2. Create Virtual Environment (Recommended)

```bash
cd pyconth-2025

# Create virtual environment
python -m venv venv

# Activate it
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

### 3. Install Python Dependencies

```bash
cd python
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python -c "import pennylane; print('PennyLane:', pennylane.__version__)"
python -c "import torch; print('PyTorch:', torch.__version__)"
python -c "import numpy; print('NumPy:', numpy.__version__)"
```

Expected output:
```
PennyLane: 0.33.x
PyTorch: 2.x.x
NumPy: 1.24.x
```

### 5. Test Quantum Classifier

```bash
python quantum_classifier.py
```

If successful, you should see training output and plots generated in `../results/plots/`.

---

## C++ Setup (Optional)

Only needed if you want to run C++ benchmarks.

### Prerequisites

**macOS:**
```bash
# Install Xcode Command Line Tools
xcode-select --install

# Install CMake
brew install cmake
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install build-essential cmake
```

**Windows:**
- Install [Visual Studio 2019+](https://visualstudio.microsoft.com/) with C++ tools
- Install [CMake](https://cmake.org/download/)

### Build C++ Simulator

```bash
cd cpp
mkdir build
cd build

# Configure
cmake -DCMAKE_BUILD_TYPE=Release ..

# Build
cmake --build .
# Or simply: make

# Run
./bin/quantum_simulator
```

### Expected Output

```
============================================================
HIGH-PERFORMANCE QUANTUM SIMULATOR (C++)
============================================================

============================================================
C++ Quantum Circuit Benchmark
============================================================
Qubits: 4
Layers: 3
Executions: 100
------------------------------------------------------------
Total time: 0.001234s
Average time per execution: 0.000012s
Executions per second: 81037.20
============================================================
```

### Troubleshooting C++

**Error: "CMake not found"**
```bash
# macOS
brew install cmake

# Ubuntu
sudo apt install cmake
```

**Error: "Compiler not found"**
```bash
# macOS
xcode-select --install

# Ubuntu
sudo apt install build-essential
```

---

## Rust Setup (Optional)

Only needed if you want to run Rust benchmarks.

### 1. Install Rust

Visit [rustup.rs](https://rustup.rs) or run:

```bash
# macOS/Linux
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh

# Follow the prompts, then reload shell
source $HOME/.cargo/env
```

**Windows**: Download and run `rustup-init.exe` from [rustup.rs](https://rustup.rs)

### 2. Verify Installation

```bash
rustc --version
cargo --version
```

### 3. Build and Run Rust Simulator

```bash
cd rust

# Build in release mode (optimized)
cargo build --release

# Run
cargo run --release
```

### Expected Output

```
============================================================
HIGH-PERFORMANCE QUANTUM SIMULATOR (RUST)
============================================================

============================================================
Rust Quantum Circuit Benchmark
============================================================
Qubits: 4
Layers: 3
Executions: 100
------------------------------------------------------------
Total time: 0.001456s
Average time per execution: 0.000015s
Executions per second: 68681.32
============================================================
```

### Troubleshooting Rust

**Error: "cargo: command not found"**
```bash
# Reload shell environment
source $HOME/.cargo/env
```

**Slow compilation on first run**
- This is normal! Rust compiles all dependencies from scratch
- Subsequent builds will be much faster

---

## Jupyter Notebooks

### 1. Install Jupyter

Should already be installed from `requirements.txt`, but if not:

```bash
pip install jupyter ipykernel
```

### 2. Start Jupyter

```bash
cd notebooks
jupyter notebook
```

This will open your browser with the Jupyter interface.

### 3. Run Notebooks in Order

1. **01_introduction.ipynb** - Understand fundamentals
2. **02_quantum_workshop.ipynb** - Build quantum classifier
3. **03_classical_vs_quantum.ipynb** - Compare models
4. **04_language_benchmark.ipynb** - Language comparison

### Tips for Jupyter

- **Run all cells**: Kernel → Restart & Run All
- **Clear output**: Cell → All Output → Clear
- **Keyboard shortcuts**: Press `H` for help
- **Kernel issues**: Kernel → Restart if stuck

---

## Troubleshooting

### Python Issues

**Issue: "ModuleNotFoundError: No module named 'pennylane'"**

Solution:
```bash
# Make sure you're in the virtual environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Reinstall requirements
pip install -r python/requirements.txt
```

**Issue: "ImportError: cannot import name 'numpy' from 'pennylane'"**

Solution:
```bash
# Update PennyLane
pip install --upgrade pennylane
```

**Issue: Slow training**

Solutions:
- Reduce `n_epochs` for testing
- Use smaller `batch_size`
- Try `device='lightning.qubit'` (if installed)
- Reduce number of qubits or layers

### Memory Issues

**Issue: "MemoryError" or "Killed"**

Solutions:
- Reduce number of qubits (each qubit doubles memory!)
- Use fewer training samples
- Close other applications
- Consider cloud computing (Google Colab, AWS)

### Performance Issues

**Issue: Training is very slow**

Solutions:
1. Install PennyLane Lightning:
```bash
pip install pennylane-lightning
```

2. Use it in your code:
```python
qc = QuantumClassifier(n_qubits=4, n_layers=3, device_name='lightning.qubit')
```

### Visualization Issues

**Issue: Plots not showing**

Solutions:
```python
# Add this at the start of your notebook
%matplotlib inline

# Or use this for interactive plots
%matplotlib widget
```

**Issue: "RuntimeError: main thread is not in main loop"**

Solution: Restart the kernel and run again.

### Platform-Specific Issues

**macOS: "xcrun: error: invalid active developer path"**
```bash
xcode-select --install
```

**Windows: "error: Microsoft Visual C++ 14.0 is required"**
- Install [Visual Studio Build Tools](https://visualstudio.microsoft.com/downloads/)

**Linux: "Permission denied" when installing packages**
```bash
# Use virtual environment instead of system Python
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Verification Checklist

Run through this checklist to ensure everything is set up:

- [ ] Python 3.9+ installed and working
- [ ] Virtual environment created and activated
- [ ] All Python packages installed (`pip install -r requirements.txt`)
- [ ] PennyLane import works: `python -c "import pennylane"`
- [ ] PyTorch import works: `python -c "import torch"`
- [ ] Quantum classifier runs: `python quantum_classifier.py`
- [ ] Classical classifier runs: `python classical_classifier.py`
- [ ] Jupyter notebooks open: `jupyter notebook`
- [ ] (Optional) C++ simulator compiles and runs
- [ ] (Optional) Rust simulator compiles and runs

---

## Getting Help

If you encounter issues not covered here:

1. **Check error messages carefully** - They often contain the solution
2. **Search the error message** - Someone likely had the same issue
3. **PennyLane Community**: [discuss.pennylane.ai](https://discuss.pennylane.ai/)
4. **Workshop Repository**: Create an issue with your error message

---

## Next Steps

Once everything is set up:

1. ✅ Start with the Introduction notebook
2. ✅ Work through the Quantum Workshop
3. ✅ Compare models and run benchmarks
4. ✅ Experiment with your own modifications

**Ready to dive into Quantum AI? Let's go! 🚀**
