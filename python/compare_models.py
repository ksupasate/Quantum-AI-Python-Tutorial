"""
Compare Quantum and Classical classifiers on the same dataset.

This script trains both models and provides a comprehensive comparison:
- Accuracy metrics
- Training time
- Decision boundaries
- Training curves
"""

import numpy as np
import time
from quantum_classifier import QuantumClassifier
from classical_classifier import ClassicalClassifier
from utils.data_generator import generate_concentric_circles
from utils.visualization import (
    plot_decision_boundary,
    plot_training_curves,
    plot_comparison,
    plot_dataset
)
import matplotlib.pyplot as plt


def compare_models(dataset_type='circles', n_samples=200, noise=0.1,
                   n_epochs=100, learning_rate=0.01, random_state=42):
    """
    Train and compare quantum and classical classifiers.

    Args:
        dataset_type: Type of dataset to use
        n_samples: Number of samples
        noise: Noise level in dataset
        n_epochs: Number of training epochs
        learning_rate: Learning rate for both models
        random_state: Random seed

    Returns:
        Dictionary with comparison results
    """
    print("=" * 80)
    print("QUANTUM vs CLASSICAL CLASSIFIER COMPARISON")
    print("=" * 80)

    # Generate dataset
    print("\n[1/5] Generating dataset...")
    X_train, X_test, y_train, y_test = generate_concentric_circles(
        n_samples=n_samples,
        noise=noise,
        random_state=random_state
    )

    print(f"Dataset: Concentric circles")
    print(f"Training samples: {len(X_train)}")
    print(f"Test samples: {len(X_test)}")
    print(f"Features: {X_train.shape[1]}")

    # Visualize dataset
    plot_dataset(
        np.vstack([X_train, X_test]),
        np.hstack([y_train, y_test]),
        title="Dataset: Concentric Circles",
        save_path="../results/plots/dataset.png"
    )

    # Train Quantum Classifier
    print("\n[2/5] Training Quantum Classifier...")
    print("-" * 80)
    qc = QuantumClassifier(n_qubits=4, n_layers=3, device_name='default.qubit')

    start_time = time.time()
    quantum_history = qc.fit(X_train, y_train, n_epochs=n_epochs,
                            learning_rate=learning_rate, verbose=True)
    quantum_training_time = time.time() - start_time

    quantum_results = qc.evaluate(X_test, y_test)
    quantum_results['training_time'] = quantum_training_time

    print(f"\nQuantum Classifier Results:")
    print(f"  Test Accuracy: {quantum_results['accuracy']:.4f}")
    print(f"  Training Time: {quantum_training_time:.2f}s")

    # Train Classical Classifier
    print("\n[3/5] Training Classical Classifier...")
    print("-" * 80)
    cc = ClassicalClassifier(input_dim=2, hidden_dim1=16, hidden_dim2=8)

    start_time = time.time()
    classical_history = cc.fit(X_train, y_train, n_epochs=n_epochs,
                              learning_rate=learning_rate, batch_size=32, verbose=True)
    classical_training_time = time.time() - start_time

    classical_results = cc.evaluate(X_test, y_test)
    classical_results['training_time'] = classical_training_time

    print(f"\nClassical Classifier Results:")
    print(f"  Test Accuracy: {classical_results['accuracy']:.4f}")
    print(f"  Training Time: {classical_training_time:.2f}s")

    # Generate comparison visualizations
    print("\n[4/5] Generating visualizations...")
    print("-" * 80)

    # Plot decision boundaries side by side
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    # Quantum decision boundary
    from matplotlib.colors import ListedColormap
    cmap_light = ListedColormap(['#FFAAAA', '#AAAAFF'])
    cmap_bold = ListedColormap(['#FF0000', '#0000FF'])

    X_all = np.vstack([X_train, X_test])
    y_all = np.hstack([y_train, y_test])

    margin = 0.5
    step = 0.02
    x_min, x_max = X_all[:, 0].min() - margin, X_all[:, 0].max() + margin
    y_min, y_max = X_all[:, 1].min() - margin, X_all[:, 1].max() + margin
    xx, yy = np.meshgrid(np.arange(x_min, x_max, step), np.arange(y_min, y_max, step))
    grid_points = np.c_[xx.ravel(), yy.ravel()]

    # Quantum
    Z_quantum = qc.predict(grid_points).reshape(xx.shape)
    axes[0].contourf(xx, yy, Z_quantum, cmap=cmap_light, alpha=0.8)
    axes[0].scatter(X_all[:, 0], X_all[:, 1], c=y_all, cmap=cmap_bold, edgecolors='k', s=50)
    axes[0].set_title(f'Quantum Classifier (Acc: {quantum_results["accuracy"]:.4f})', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Feature 1')
    axes[0].set_ylabel('Feature 2')

    # Classical
    Z_classical = cc.predict(grid_points).reshape(xx.shape)
    axes[1].contourf(xx, yy, Z_classical, cmap=cmap_light, alpha=0.8)
    axes[1].scatter(X_all[:, 0], X_all[:, 1], c=y_all, cmap=cmap_bold, edgecolors='k', s=50)
    axes[1].set_title(f'Classical Classifier (Acc: {classical_results["accuracy"]:.4f})', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Feature 1')
    axes[1].set_ylabel('Feature 2')

    plt.suptitle('Decision Boundary Comparison', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('../results/plots/comparison_decision_boundaries.png', dpi=300, bbox_inches='tight')
    plt.close()

    # Plot training curves comparison
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    axes[0].plot(quantum_history['loss'], label='Quantum', linewidth=2, color='#1f77b4')
    axes[0].plot(classical_history['loss'], label='Classical', linewidth=2, color='#ff7f0e')
    axes[0].set_xlabel('Epoch')
    axes[0].set_ylabel('Loss')
    axes[0].set_title('Training Loss Comparison')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(quantum_history['accuracy'], label='Quantum', linewidth=2, color='#1f77b4')
    axes[1].plot(classical_history['accuracy'], label='Classical', linewidth=2, color='#ff7f0e')
    axes[1].set_xlabel('Epoch')
    axes[1].set_ylabel('Accuracy')
    axes[1].set_title('Training Accuracy Comparison')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)

    plt.suptitle('Training Curves: Quantum vs Classical', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('../results/plots/comparison_training_curves.png', dpi=300, bbox_inches='tight')
    plt.close()

    # Plot metrics comparison
    plot_comparison(quantum_results, classical_results,
                   save_path='../results/plots/comparison_metrics.png')

    # Print comprehensive comparison
    print("\n[5/5] Comparison Summary")
    print("=" * 80)
    print(f"\n{'Metric':<30} {'Quantum':<20} {'Classical':<20}")
    print("-" * 80)
    print(f"{'Test Accuracy':<30} {quantum_results['accuracy']:<20.4f} {classical_results['accuracy']:<20.4f}")
    print(f"{'Training Time (s)':<30} {quantum_training_time:<20.2f} {classical_training_time:<20.2f}")
    print(f"{'Final Training Loss':<30} {quantum_history['loss'][-1]:<20.4f} {classical_history['loss'][-1]:<20.4f}")
    print(f"{'Final Training Accuracy':<30} {quantum_history['accuracy'][-1]:<20.4f} {classical_history['accuracy'][-1]:<20.4f}")

    # Determine winner
    print("\n" + "=" * 80)
    print("ANALYSIS:")
    print("-" * 80)

    if quantum_results['accuracy'] > classical_results['accuracy']:
        diff = quantum_results['accuracy'] - classical_results['accuracy']
        print(f"✓ Quantum classifier achieved {diff*100:.2f}% higher accuracy")
    elif classical_results['accuracy'] > quantum_results['accuracy']:
        diff = classical_results['accuracy'] - quantum_results['accuracy']
        print(f"✓ Classical classifier achieved {diff*100:.2f}% higher accuracy")
    else:
        print("✓ Both classifiers achieved the same accuracy")

    if quantum_training_time < classical_training_time:
        speedup = classical_training_time / quantum_training_time
        print(f"✓ Quantum training was {speedup:.2f}x faster")
    else:
        speedup = quantum_training_time / classical_training_time
        print(f"✓ Classical training was {speedup:.2f}x faster")

    print("\nNOTE: Quantum advantage depends on:")
    print("  - Problem complexity and structure")
    print("  - Quantum hardware quality (current: simulator)")
    print("  - Data encoding strategy")
    print("  - Circuit architecture")
    print("=" * 80)

    return {
        'quantum': {
            'model': qc,
            'history': quantum_history,
            'results': quantum_results
        },
        'classical': {
            'model': cc,
            'history': classical_history,
            'results': classical_results
        }
    }


if __name__ == "__main__":
    results = compare_models(
        dataset_type='circles',
        n_samples=200,
        noise=0.1,
        n_epochs=100,
        learning_rate=0.01,
        random_state=42
    )

    print("\nAll visualizations saved to ../results/plots/")
    print("Comparison completed successfully!")
