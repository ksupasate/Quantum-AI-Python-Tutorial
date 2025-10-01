# C++ Quantum Circuit Simulator

High-performance quantum circuit simulator implemented in C++ for benchmarking against Python and Rust implementations.

## Features

- **State vector simulation** with efficient memory management
- **Quantum gates**: RX, RY, RZ, Rot (general rotation), CNOT
- **Pauli-Z measurement** for expectation values
- **Optimized performance** with -O3 compilation flags
- **Scalable** to multiple qubits (limited by memory: 2^n complex numbers)

## Building

### Prerequisites

- C++ compiler with C++17 support (GCC 7+, Clang 5+, MSVC 2017+)
- CMake 3.15 or higher
- (Optional) OpenMP for parallelization

### Build Instructions

```bash
# From the cpp/ directory
mkdir build
cd build
cmake ..
make

# Run the simulator
./bin/quantum_simulator
```

### Build Options

**Release build (optimized)**:
```bash
cmake -DCMAKE_BUILD_TYPE=Release ..
make
```

**Debug build**:
```bash
cmake -DCMAKE_BUILD_TYPE=Debug ..
make
```

**With OpenMP support** (if available):
CMake will automatically detect and enable OpenMP if available on your system.

## Usage

The simulator includes built-in benchmarks that run automatically:

```bash
./bin/quantum_simulator
```

This will benchmark quantum circuit simulation with:
- 4 qubits, 3 layers, 100 executions
- 6 qubits, 3 layers, 50 executions
- 8 qubits, 3 layers, 20 executions

## Performance

The C++ implementation is designed for maximum performance:

- **Direct state vector manipulation** (no overhead)
- **Optimized gate operations** with minimal memory allocation
- **Efficient CNOT implementation** using bit manipulation
- **Compiled to native machine code** with -O3 optimizations

Expected performance (on modern CPU):
- ~10-100x faster than Python (depending on configuration)
- Similar performance to Rust
- Microsecond-level execution times for small circuits

## Code Structure

```cpp
QuantumSimulator     // Main simulator class
├── applyRY()       // Y-axis rotation gate
├── applyRZ()       // Z-axis rotation gate
├── applyRX()       // X-axis rotation gate
├── applyRot()      // General rotation gate
├── applyCNOT()     // Controlled-NOT gate
└── measurePauliZ() // Pauli-Z expectation value

QuantumCircuit       // Circuit builder for benchmarking
└── execute()       // Run the circuit
```

## Memory Requirements

The simulator uses a state vector of size 2^n complex numbers (16 bytes each):

| Qubits | Memory Required |
|--------|-----------------|
| 4      | 512 bytes       |
| 8      | 8 KB            |
| 12     | 128 KB          |
| 16     | 2 MB            |
| 20     | 32 MB           |
| 24     | 512 MB          |
| 28     | 8 GB            |

## Extending the Simulator

To add new gates, follow this pattern:

```cpp
void QuantumSimulator::applyMyGate(int qubit, double param) {
    StateVector new_state(state_size);

    // Implement gate logic here
    for (int i = 0; i < state_size; ++i) {
        // Calculate new state
    }

    state = new_state;
}
```

## Comparison with Python

C++ advantages:
- **10-100x faster execution**
- **Lower memory overhead**
- **Fine-grained control** over memory and CPU
- **No GIL** (Global Interpreter Lock)

Python advantages:
- **Easier to write and prototype**
- **Rich ecosystem** (PennyLane, Qiskit)
- **Better for ML integration**

## License

This is educational/benchmark code for the PyCon Thailand 2025 workshop.
