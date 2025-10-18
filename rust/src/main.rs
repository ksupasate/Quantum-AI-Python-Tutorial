/**
 * High-Performance Quantum Circuit Simulator in Rust
 *
 * This implements a quantum circuit simulator using state vector simulation.
 * Designed for performance comparison with Python and C++ implementations.
 *
 * Features:
 * - Safe state vector representation with Rust's ownership model
 * - Basic quantum gates (RY, Rot, CNOT)
 * - Circuit execution benchmarking
 * - Memory-safe with zero-cost abstractions
 */

use num_complex::Complex64;
use rand::Rng;
use std::f64::consts::PI;
use std::time::Instant;

#[cfg(unix)]
use libc::{getrusage, rusage, RUSAGE_SELF};

/// Get current RSS (Resident Set Size) memory usage in MB
#[cfg(target_os = "macos")]
fn get_memory_usage_mb() -> f64 {
    unsafe {
        let mut usage = std::mem::zeroed::<rusage>();
        getrusage(RUSAGE_SELF, &mut usage);
        // On macOS, ru_maxrss is in bytes
        usage.ru_maxrss as f64 / 1024.0 / 1024.0
    }
}

#[cfg(target_os = "linux")]
fn get_memory_usage_mb() -> f64 {
    unsafe {
        let mut usage = std::mem::zeroed::<rusage>();
        getrusage(RUSAGE_SELF, &mut usage);
        // On Linux, ru_maxrss is in KB
        usage.ru_maxrss as f64 / 1024.0
    }
}

#[cfg(not(unix))]
fn get_memory_usage_mb() -> f64 {
    0.0 // Unknown platform
}

/// Quantum Simulator using state vector representation
pub struct QuantumSimulator {
    n_qubits: usize,
    state_size: usize,
    state: Vec<Complex64>,
}

impl QuantumSimulator {
    /// Create a new quantum simulator with n qubits
    pub fn new(n_qubits: usize) -> Self {
        let state_size = 1 << n_qubits;
        let mut state = vec![Complex64::new(0.0, 0.0); state_size];
        state[0] = Complex64::new(1.0, 0.0); // Initialize to |0...0>

        Self {
            n_qubits,
            state_size,
            state,
        }
    }

    /// Get number of qubits
    pub fn num_qubits(&self) -> usize {
        self.n_qubits
    }

    /// Reset to |0...0> state
    pub fn reset(&mut self) {
        self.state.fill(Complex64::new(0.0, 0.0));
        self.state[0] = Complex64::new(1.0, 0.0);
    }

    /// Get state index with specific bit value at qubit position
    #[inline]
    fn get_index(&self, idx: usize, qubit: usize, bit: usize) -> usize {
        (idx & !(1 << qubit)) | (bit << qubit)
    }

    /// Apply RY gate (rotation around Y-axis)
    pub fn apply_ry(&mut self, qubit: usize, theta: f64) {
        let cos_half = (theta / 2.0).cos();
        let sin_half = (theta / 2.0).sin();

        let mut new_state = vec![Complex64::new(0.0, 0.0); self.state_size];

        for i in 0..self.state_size {
            let idx0 = self.get_index(i, qubit, 0);
            let idx1 = self.get_index(i, qubit, 1);

            if (i & (1 << qubit)) != 0 {
                // Qubit is in |1> state
                new_state[i] = -sin_half * self.state[idx0] + cos_half * self.state[idx1];
            } else {
                // Qubit is in |0> state
                new_state[i] = cos_half * self.state[idx0] + sin_half * self.state[idx1];
            }
        }

        self.state = new_state;
    }

    /// Apply RZ gate (rotation around Z-axis)
    pub fn apply_rz(&mut self, qubit: usize, phi: f64) {
        let phase0 = Complex64::new(0.0, -phi / 2.0).exp();
        let phase1 = Complex64::new(0.0, phi / 2.0).exp();

        for i in 0..self.state_size {
            if (i & (1 << qubit)) != 0 {
                self.state[i] *= phase1;
            } else {
                self.state[i] *= phase0;
            }
        }
    }

    /// Apply RX gate (rotation around X-axis)
    pub fn apply_rx(&mut self, qubit: usize, theta: f64) {
        let cos_half = (theta / 2.0).cos();
        let sin_half = (theta / 2.0).sin();
        let i_unit = Complex64::new(0.0, 1.0);

        let mut new_state = vec![Complex64::new(0.0, 0.0); self.state_size];

        for i in 0..self.state_size {
            let idx0 = self.get_index(i, qubit, 0);
            let idx1 = self.get_index(i, qubit, 1);

            if (i & (1 << qubit)) != 0 {
                new_state[i] = cos_half * self.state[idx1] - i_unit * sin_half * self.state[idx0];
            } else {
                new_state[i] = cos_half * self.state[idx0] - i_unit * sin_half * self.state[idx1];
            }
        }

        self.state = new_state;
    }

    /// Apply general rotation gate (Rot = RZ(phi) RY(theta) RZ(omega))
    pub fn apply_rot(&mut self, qubit: usize, phi: f64, theta: f64, omega: f64) {
        self.apply_rz(qubit, omega);
        self.apply_ry(qubit, theta);
        self.apply_rz(qubit, phi);
    }

    /// Apply CNOT gate
    pub fn apply_cnot(&mut self, control: usize, target: usize) {
        for i in 0..self.state_size {
            if (i & (1 << control)) != 0 {
                // Control qubit is |1>, flip target
                let flipped = i ^ (1 << target);
                if i < flipped {
                    self.state.swap(i, flipped);
                }
            }
        }
    }

    /// Measure expectation value of Pauli-Z on a qubit
    pub fn measure_pauli_z(&self, qubit: usize) -> f64 {
        let mut expectation = 0.0;

        for i in 0..self.state_size {
            let prob = self.state[i].norm_sqr();
            if (i & (1 << qubit)) != 0 {
                expectation -= prob; // |1> state contributes -1
            } else {
                expectation += prob; // |0> state contributes +1
            }
        }

        expectation
    }
}

/// Quantum Circuit for benchmarking
pub struct QuantumCircuit {
    n_qubits: usize,
    n_layers: usize,
    params: Vec<Vec<Vec<f64>>>,
    input_data: Vec<f64>,
}

impl QuantumCircuit {
    /// Create a new quantum circuit with random parameters
    pub fn new(n_qubits: usize, n_layers: usize) -> Self {
        let mut rng = rand::thread_rng();

        // Initialize random parameters
        let params: Vec<Vec<Vec<f64>>> = (0..n_layers)
            .map(|_| {
                (0..n_qubits)
                    .map(|_| {
                        vec![
                            rng.gen_range(0.0..PI),
                            rng.gen_range(0.0..PI),
                            rng.gen_range(0.0..PI),
                        ]
                    })
                    .collect()
            })
            .collect();

        // Initialize random input
        let input_data: Vec<f64> = (0..n_qubits).map(|_| rng.gen_range(-PI..PI)).collect();

        Self {
            n_qubits,
            n_layers,
            params,
            input_data,
        }
    }

    /// Execute the circuit
    pub fn execute(&self, sim: &mut QuantumSimulator) -> f64 {
        sim.reset();

        // Encoding layer
        for i in 0..self.n_qubits {
            sim.apply_ry(i, self.input_data[i]);
        }

        // Variational layers
        for layer in 0..self.n_layers {
            // Parameterized rotations
            for i in 0..self.n_qubits {
                sim.apply_rot(
                    i,
                    self.params[layer][i][0],
                    self.params[layer][i][1],
                    self.params[layer][i][2],
                );
            }

            // Entangling layer
            for i in 0..self.n_qubits {
                sim.apply_cnot(i, (i + 1) % self.n_qubits);
            }
        }

        // Measurement
        sim.measure_pauli_z(0)
    }
}

/// Run benchmark with specified configuration
fn run_benchmark(n_qubits: usize, n_layers: usize, n_executions: usize) {
    println!("\n{}", "=".repeat(60));
    println!("Rust Quantum Circuit Benchmark");
    println!("{}", "=".repeat(60));
    println!("Qubits: {}", n_qubits);
    println!("Layers: {}", n_layers);
    println!("Executions: {}", n_executions);
    println!("{}", "-".repeat(60));

    // Get initial memory
    let mem_before = get_memory_usage_mb();

    // Create simulator and circuit
    let mut sim = QuantumSimulator::new(n_qubits);
    let circuit = QuantumCircuit::new(n_qubits, n_layers);

    // Warm-up run
    let _ = circuit.execute(&mut sim);

    // Benchmark execution
    let start = Instant::now();

    for _ in 0..n_executions {
        let _result = circuit.execute(&mut sim);
    }

    let duration = start.elapsed();

    // Get final memory
    let mem_after = get_memory_usage_mb();
    let mem_used = mem_after - mem_before;

    // Calculate metrics
    let total_time = duration.as_secs_f64();
    let avg_time = total_time / n_executions as f64;
    let exec_per_sec = n_executions as f64 / total_time;

    println!("Total time: {:.6}s", total_time);
    println!("Average time per execution: {:.6}s", avg_time);
    println!("Executions per second: {:.2}", exec_per_sec);
    println!("Memory used: {:.2} MB", mem_used.max(0.0));
    println!("{}", "=".repeat(60));
}

fn main() {
    println!("\n{}", "=".repeat(60));
    println!("HIGH-PERFORMANCE QUANTUM SIMULATOR (RUST)");
    println!("{}", "=".repeat(60));

    // Run benchmarks with different configurations
    run_benchmark(4, 3, 100);
    run_benchmark(6, 3, 50);
    run_benchmark(8, 3, 20);

    // Test simulator functionality
    println!("\nFunctionality Test:");
    println!("{}", "-".repeat(60));
    let mut test_sim = QuantumSimulator::new(2);
    println!("Created simulator with {} qubits", test_sim.num_qubits());

    test_sim.apply_ry(0, PI / 4.0);
    test_sim.apply_cnot(0, 1);

    println!("2-qubit circuit test:");
    println!(
        "Pauli-Z expectation on qubit 0: {:.6}",
        test_sim.measure_pauli_z(0)
    );
    println!(
        "Pauli-Z expectation on qubit 1: {:.6}",
        test_sim.measure_pauli_z(1)
    );

    println!("\nBenchmark completed!");
}
