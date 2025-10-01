# How to Build a Quantum AI Model with Python

**PyCon Thailand 2025 Workshop**

A comprehensive hands-on workshop exploring Quantum Machine Learning, comparing Quantum vs Classical AI, and benchmarking Python, C++, and Rust implementations.

![Quantum AI](https://img.shields.io/badge/Quantum-AI-blue)
![Python](https://img.shields.io/badge/Python-3.9+-green)
![C++](https://img.shields.io/badge/C++-17-orange)
![Rust](https://img.shields.io/badge/Rust-1.70+-red)

## 🎯 Workshop Overview

This workshop provides a complete journey through Quantum Machine Learning:

1. **Understanding Quantum AI** - Does it exist? Is it better?
2. **Building Quantum Classifiers** - Hands-on with PennyLane
3. **Quantum vs Classical Comparison** - Head-to-head performance analysis
4. **Multi-Language Benchmarking** - Python, C++, and Rust implementations

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- (Optional) C++ compiler with C++17 support
- (Optional) Rust 1.70 or higher

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/pyconth-2025.git
cd pyconth-2025

# Install Python dependencies
cd python
pip install -r requirements.txt

# Verify installation
python -c "import pennylane; print('PennyLane version:', pennylane.__version__)"
```

### Run Your First Quantum Classifier

```bash
cd python
python quantum_classifier.py
```

### Compare Quantum vs Classical AI

```bash
python compare_models.py
```

## 📚 Project Structure

```
pyconth-2025/
├── python/                      # Python implementations
│   ├── quantum_classifier.py   # Quantum ML model (PennyLane)
│   ├── classical_classifier.py # Classical ML model (PyTorch)
│   ├── compare_models.py       # Direct comparison
│   ├── benchmark_quantum.py    # Python benchmarks
│   ├── utils/                  # Data generation & visualization
│   └── requirements.txt
├── cpp/                         # C++ high-performance simulator
│   ├── quantum_simulator.cpp
│   ├── CMakeLists.txt
│   └── README.md
├── rust/                        # Rust safe quantum simulator
│   ├── src/main.rs
│   ├── Cargo.toml
│   └── README.md
├── notebooks/                   # Jupyter workshop notebooks
│   ├── 01_introduction.ipynb
│   ├── 02_quantum_workshop.ipynb
│   ├── 03_classical_vs_quantum.ipynb
│   └── 04_language_benchmark.ipynb
├── results/                     # Output directory
│   ├── plots/                   # Visualizations
│   └── benchmarks/              # Performance data
└── docs/                        # Additional documentation
```

## 🧪 Workshop Content

### Part 1: Introduction - Does Quantum AI Actually Exist?

**Topics:**
- What is Quantum Machine Learning?
- Current state of Quantum AI (NISQ era)
- Quantum advantage vs quantum supremacy
- Why learn quantum ML today?

**Notebook:** [`01_introduction.ipynb`](notebooks/01_introduction.ipynb)

### Part 2: Building a Quantum Classifier

**Topics:**
- Data encoding with AngleEmbedding
- Variational quantum circuits
- Hybrid quantum-classical training
- Evaluating quantum models

**Files:**
- Notebook: [`02_quantum_workshop.ipynb`](notebooks/02_quantum_workshop.ipynb)
- Code: [`quantum_classifier.py`](python/quantum_classifier.py)

**What You'll Build:**
```python
from quantum_classifier import QuantumClassifier

# Create quantum classifier
qc = QuantumClassifier(n_qubits=4, n_layers=3)

# Train on data
qc.fit(X_train, y_train, n_epochs=100)

# Make predictions
predictions = qc.predict(X_test)
```

### Part 3: Quantum vs Classical AI Comparison

**Topics:**
- Training both models on the same dataset
- Performance metrics comparison
- When does quantum help?
- Current limitations

**Files:**
- Notebook: [`03_classical_vs_quantum.ipynb`](notebooks/03_classical_vs_quantum.ipynb)
- Code: [`compare_models.py`](python/compare_models.py)

**Results:**
- Decision boundary visualizations
- Training curves comparison
- Accuracy and timing metrics

### Part 4: Language Comparison

**Topics:**
- Python: Orchestration and prototyping
- C++: High-performance simulation
- Rust: Safe and fast systems
- Benchmark results

**Files:**
- Notebook: [`04_language_benchmark.ipynb`](notebooks/04_language_benchmark.ipynb)
- Python: [`benchmark_quantum.py`](python/benchmark_quantum.py)
- C++: [`quantum_simulator.cpp`](cpp/quantum_simulator.cpp)
- Rust: [`main.rs`](rust/src/main.rs)

## 🔬 Running Benchmarks

### Python Benchmark

```bash
cd python
python benchmark_quantum.py
```

### C++ Benchmark

```bash
cd cpp
mkdir build && cd build
cmake -DCMAKE_BUILD_TYPE=Release ..
make
./bin/quantum_simulator
```

### Rust Benchmark

```bash
cd rust
cargo run --release
```

## 📊 Example Results

### Quantum vs Classical Comparison

| Model | Test Accuracy | Training Time | Parameters |
|-------|--------------|---------------|------------|
| Quantum | 0.95 | 45.2s | 36 |
| Classical | 0.93 | 12.3s | 186 |

*Results may vary based on hardware and configuration*

### Language Performance (4 qubits, 3 layers, 100 executions)

| Language | Avg Time/Exec | Speedup | Memory |
|----------|---------------|---------|--------|
| Python | 1.2ms | 1x | ~50MB |
| C++ | 0.015ms | **80x** | ~1MB |
| Rust | 0.016ms | **75x** | ~1MB |

## 🎓 Learning Path

### Beginner
1. Start with **Part 1** (Introduction) to understand fundamentals
2. Follow **Part 2** (Quantum Workshop) to build your first model
3. Use the interactive notebooks in Jupyter

### Intermediate
1. Experiment with different datasets and architectures
2. Compare **Part 3** results with your own experiments
3. Modify the quantum circuit structure

### Advanced
1. Implement custom quantum gates
2. Build **Part 4** benchmarks for different circuit depths
3. Explore C++ and Rust implementations
4. Try real quantum hardware (IBM Quantum, AWS Braket)

## 🛠️ Key Technologies

### Quantum ML
- **PennyLane**: Quantum machine learning framework
- **NumPy**: Numerical computing
- **Matplotlib**: Visualization

### Classical ML
- **PyTorch**: Neural networks
- **Scikit-learn**: Classical ML algorithms

### Performance
- **C++17**: High-performance computing
- **Rust**: Memory-safe systems programming

## 📖 Additional Resources

### Documentation
- [PennyLane Documentation](https://pennylane.ai/)
- [Qiskit Tutorials](https://qiskit.org/learn)
- [Quantum Computing for the Very Curious](https://quantum.country/)

### Online Courses
- [Xanadu Quantum Codebook](https://codebook.xanadu.ai/)
- [IBM Quantum Learning](https://learning.quantum.ibm.com/)
- [Microsoft Quantum Katas](https://github.com/microsoft/QuantumKatas)

### Community
- [Quantum Computing Stack Exchange](https://quantumcomputing.stackexchange.com/)
- [PennyLane Discussion Forum](https://discuss.pennylane.ai/)
- [r/QuantumComputing](https://www.reddit.com/r/QuantumComputing/)

## 🤝 Contributing

This is an educational workshop project. Feel free to:
- Report issues
- Suggest improvements
- Share your experiments
- Create pull requests

## ⚠️ Important Notes

### Current Limitations
1. **Quantum Simulators**: We use classical computers simulating quantum behavior
2. **NISQ Era**: Real quantum computers are noisy and limited
3. **No Proven Advantage**: Quantum ML hasn't shown clear advantage for practical problems yet
4. **Research Field**: Technology is rapidly evolving

### Best Practices
- Start with small circuits (4-8 qubits)
- Use simulators for learning
- Focus on understanding concepts
- Experiment with different architectures
- Compare with classical baselines

## 📄 License

This project is created for educational purposes for PyCon Thailand 2025.

## 🙏 Acknowledgments

- PennyLane team for the excellent quantum ML framework
- PyCon Thailand 2025 organizers
- Quantum computing research community

## 📧 Contact

For questions or feedback about this workshop:
- Create an issue in this repository
- Contact the workshop organizers

---

**Built with ❤️ for PyCon Thailand 2025**

*Start your quantum computing journey today!* 🚀

## 🎯 Key Takeaways

1. ✅ **Quantum AI exists** but is in early research stage
2. ✅ **Python is the best** language to start learning QML
3. ✅ **Hybrid approaches** combine quantum and classical strengths
4. ✅ **C++ and Rust** provide performance for production systems
5. ✅ **Now is the time** to learn - be ready for the quantum future!
