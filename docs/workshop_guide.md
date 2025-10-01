# Workshop Guide: How to Build a Quantum AI Model with Python

Complete guide for instructors and participants for the PyCon Thailand 2025 workshop.

## Workshop Overview

**Duration**: 3-4 hours
**Level**: Intermediate (basic Python and ML knowledge helpful)
**Format**: Hands-on coding with interactive notebooks

---

## Learning Objectives

By the end of this workshop, participants will:

1. ✅ Understand what Quantum Machine Learning is and its current state
2. ✅ Build a Variational Quantum Circuit classifier from scratch
3. ✅ Compare quantum and classical AI performance
4. ✅ Understand the role of Python, C++, and Rust in quantum computing
5. ✅ Be able to experiment with quantum ML algorithms independently

---

## Prerequisites

### Required Knowledge
- **Python**: Comfortable with functions, classes, NumPy
- **Machine Learning**: Basic understanding of training loops, loss functions
- **Linear Algebra**: Vectors, matrices (helpful but not essential)

### Nice to Have
- Experience with PyTorch or TensorFlow
- Basic quantum computing concepts
- Familiarity with Jupyter notebooks

### Technical Setup
- Complete the [Setup Guide](setup_guide.md) before the workshop
- Bring a laptop with Python 3.9+ installed
- Have at least 8GB RAM

---

## Workshop Schedule

### Part 1: Introduction (30-45 minutes)

**Topics:**
- What is Quantum Computing?
- What is Quantum Machine Learning?
- Does Quantum AI really exist?
- Current state: NISQ era
- Why learn QML today?

**Activities:**
- Interactive visualization of qubits vs classical bits
- Discussion of quantum advantage
- Q&A about quantum computing myths

**Notebook:** `01_introduction.ipynb`

**Key Concepts:**
- Superposition
- Entanglement
- Quantum advantage vs supremacy
- NISQ (Noisy Intermediate-Scale Quantum)

---

### Part 2: Building Quantum Classifier (60-75 minutes)

**Topics:**
- Data encoding in quantum states
- Variational quantum circuits
- Quantum gates (RY, Rot, CNOT)
- Hybrid quantum-classical training
- Measurement and predictions

**Activities:**
- Generate concentric circles dataset
- Implement angle embedding
- Build variational quantum circuit
- Train with Adam optimizer
- Visualize decision boundaries

**Notebook:** `02_quantum_workshop.ipynb`

**Hands-on Exercises:**
1. Modify number of qubits (2, 4, 8)
2. Change circuit depth (layers)
3. Experiment with different datasets
4. Adjust hyperparameters

**Key Concepts:**
- AngleEmbedding
- Parameterized quantum circuits
- Expectation values
- Gradient descent on quantum circuits

---

### Break (15 minutes)

Coffee, networking, and troubleshooting

---

### Part 3: Quantum vs Classical Comparison (45-60 minutes)

**Topics:**
- Classical neural networks review
- Fair comparison methodology
- Performance metrics
- When does quantum help?
- Current limitations

**Activities:**
- Train both models on same data
- Compare training times
- Compare accuracies
- Analyze decision boundaries
- Discuss results

**Notebook:** `03_classical_vs_quantum.ipynb`

**Discussion Points:**
- Why quantum didn't dominate?
- What problems favor quantum?
- Role of quantum hardware vs simulators
- Future of hybrid approaches

**Key Concepts:**
- Fair benchmarking
- Quantum advantage criteria
- Hybrid quantum-classical systems
- Realistic expectations

---

### Part 4: Language Comparison (45-60 minutes)

**Topics:**
- Why Python for quantum ML?
- C++ for high performance
- Rust for safe systems
- Language trade-offs
- Hybrid implementations

**Activities:**
- Run Python benchmark
- Build and run C++ simulator
- Build and run Rust simulator
- Compare performance results
- Discuss use cases

**Notebook:** `04_language_benchmark.ipynb`

**Benchmarking:**
- Execution time comparison
- Memory usage analysis
- Scalability testing
- Development speed vs runtime speed

**Key Concepts:**
- Interpreted vs compiled languages
- Foreign Function Interface (FFI)
- Zero-cost abstractions
- Performance optimization

---

### Wrap-up and Q&A (15-20 minutes)

**Topics:**
- Summary of key learnings
- Next steps for learning
- Resources and communities
- Future of quantum ML

**Discussion:**
- What surprised you?
- What would you like to explore further?
- Real-world applications?

---

## Teaching Tips

### For Instructors

#### Before the Workshop
1. **Test all code** on your machine
2. **Prepare backup** for internet issues (offline copies)
3. **Have examples ready** for common errors
4. **Create a shared doc** for participants to post questions
5. **Test timing** - adjust based on audience level

#### During the Workshop
1. **Start with environment check** - verify everyone can run code
2. **Use live coding** for key concepts
3. **Encourage experimentation** - "break the code and fix it"
4. **Take regular breaks** - quantum computing is mentally demanding
5. **Have TAs available** for debugging help

#### Common Pitfalls
- **Memory issues**: Warn about exponential scaling (2^n qubits)
- **Slow training**: Reduce epochs for demos, increase for homework
- **Installation problems**: Have a cloud backup (Google Colab)
- **Theory overload**: Balance concepts with hands-on coding

#### Engagement Strategies
- **Poll the audience**: "Who has used quantum computers before?"
- **Pair programming**: Have participants work in pairs
- **Share results**: Compare different hyperparameter choices
- **Real examples**: Show quantum chemistry, optimization problems

---

## For Participants

### Before the Workshop
- [ ] Complete the [Setup Guide](setup_guide.md)
- [ ] Test Python installation
- [ ] Clone the repository
- [ ] Skim the Introduction notebook
- [ ] Bring questions!

### During the Workshop
- **Type along** with the instructor (don't just watch)
- **Experiment** with different parameters
- **Ask questions** when confused
- **Help neighbors** if they're stuck
- **Take notes** on interesting observations

### After the Workshop
1. **Re-run notebooks** on your own
2. **Try different datasets** (moons, spirals)
3. **Modify architectures** (more layers, different gates)
4. **Explore PennyLane tutorials**
5. **Join quantum computing communities**

### Homework Challenges

**Beginner:**
1. Change dataset to `make_moons` instead of circles
2. Increase epochs to 200 and observe convergence
3. Add more visualization to training loop

**Intermediate:**
4. Implement a different quantum gate (RX, RZ)
5. Try different optimizers (GradientDescentOptimizer, AdagradOptimizer)
6. Create a 3-class classifier (modify circuit for multi-class)

**Advanced:**
7. Implement amplitude embedding instead of angle embedding
8. Add regularization to prevent overfitting
9. Try quantum transfer learning
10. Run on real quantum hardware (IBM Quantum)

---

## Resources for Deep Dive

### Online Courses
- **Xanadu Quantum Codebook**: Interactive PennyLane tutorials
- **IBM Quantum Learning**: Free quantum computing courses
- **Qiskit Textbook**: Open-source quantum computing book
- **Microsoft Q# Tutorials**: Alternative quantum language

### Research Papers
- "Quantum Machine Learning" by Biamonte et al. (2017)
- "Variational Quantum Algorithms" by Cerezo et al. (2021)
- "The power of quantum neural networks" by Abbas et al. (2021)

### Books
- "Quantum Computation and Quantum Information" by Nielsen & Chuang
- "Programming Quantum Computers" by Johnston, Harrigan & Gimeno-Segovia
- "Learn Quantum Computing with Python and Q#" by Kaiser & Granade

### Communities
- PennyLane Discussion Forum
- Quantum Computing Stack Exchange
- r/QuantumComputing subreddit
- Qiskit Slack community

### Practice Platforms
- **IBM Quantum Experience**: Free access to real quantum computers
- **AWS Braket**: Cloud quantum computing service
- **Google Quantum AI**: Research and tools
- **Xanadu Quantum Cloud**: PennyLane cloud access

---

## FAQ

### Q: Do I need a quantum computer to run this workshop?
**A:** No! We use quantum simulators that run on regular computers.

### Q: Is quantum AI better than classical AI?
**A:** Not yet for most problems. We're still in the research phase.

### Q: Can I run this on Google Colab?
**A:** Yes! Upload the notebooks and install dependencies with `!pip install pennylane torch`.

### Q: How many qubits can I simulate on my laptop?
**A:** Typically 15-20 qubits. Beyond that, you need supercomputers or real quantum hardware.

### Q: Do I need to know quantum physics?
**A:** No! We focus on practical ML applications. Physics knowledge helps but isn't required.

### Q: Which language should I learn first?
**A:** Python! It's the best for learning and prototyping. Add C++/Rust later for performance.

### Q: Can I use this for my research/project?
**A:** Yes! The code is educational and you're free to build upon it.

### Q: How do I run on real quantum hardware?
**A:** Sign up for IBM Quantum or AWS Braket, then change the device in PennyLane.

### Q: Is quantum computing secure?
**A:** Quantum computers can break some encryption, but also enable quantum cryptography.

### Q: When will quantum computers be practical?
**A:** Predictions vary from 5-20 years for widespread practical quantum advantage.

---

## Troubleshooting During Workshop

### Quick Fixes

**"My code is running too slow"**
```python
# Reduce epochs for testing
n_epochs = 20  # instead of 100

# Use fewer samples
X_train = X_train[:50]  # first 50 samples only
```

**"Out of memory error"**
```python
# Reduce number of qubits
n_qubits = 2  # instead of 4 or 8
```

**"Import error"**
```bash
# Reinstall in notebook
!pip install --upgrade pennylane torch
```

**"Can't open Jupyter"**
```bash
# Try this instead
jupyter lab
# or
python -m jupyter notebook
```

---

## Post-Workshop Survey

Collect feedback on:
1. Was the difficulty level appropriate?
2. Were the hands-on exercises helpful?
3. Which part was most interesting?
4. Which part was most confusing?
5. What would you like to see in future workshops?
6. Would you recommend this to others?

---

## Follow-up Materials

### Provide participants:
- [ ] Link to GitHub repository
- [ ] Slides (if any)
- [ ] Additional resources list
- [ ] Certificate of completion (optional)
- [ ] Contact information for questions
- [ ] Link to community Slack/Discord

---

## Future Workshop Ideas

Based on this workshop, you could create:
1. **Advanced QML**: Quantum GANs, quantum reinforcement learning
2. **Quantum Chemistry**: Drug discovery applications
3. **Quantum Optimization**: QAOA for combinatorial problems
4. **Hardware Workshop**: Hands-on with real quantum computers
5. **Quantum Software Engineering**: Building production QML systems

---

**Good luck with the workshop! 🚀🔬**

Questions? Open an issue in the repository or contact the organizers.
