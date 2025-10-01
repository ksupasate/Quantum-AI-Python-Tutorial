"""
Visualization utilities for Quantum vs Classical AI comparison.
Creates plots for decision boundaries, training curves, and benchmarks.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap


def plot_decision_boundary(X, y, predict_fn, title="Decision Boundary", save_path=None):
    """
    Plot decision boundary for binary classification.

    Args:
        X: Input features (2D)
        y: True labels
        predict_fn: Function that takes X and returns predictions
        title: Plot title
        save_path: Path to save the plot (optional)
    """
    # Create color maps
    cmap_light = ListedColormap(['#FFAAAA', '#AAAAFF'])
    cmap_bold = ListedColormap(['#FF0000', '#0000FF'])

    # Create mesh grid
    margin = 0.5
    step = 0.02
    x_min, x_max = X[:, 0].min() - margin, X[:, 0].max() + margin
    y_min, y_max = X[:, 1].min() - margin, X[:, 1].max() + margin

    xx, yy = np.meshgrid(
        np.arange(x_min, x_max, step),
        np.arange(y_min, y_max, step)
    )

    # Get predictions for mesh grid
    grid_points = np.c_[xx.ravel(), yy.ravel()]
    Z = predict_fn(grid_points)
    Z = Z.reshape(xx.shape)

    # Plot
    plt.figure(figsize=(10, 8))
    plt.contourf(xx, yy, Z, cmap=cmap_light, alpha=0.8)
    plt.scatter(X[:, 0], X[:, 1], c=y, cmap=cmap_bold, edgecolors='k', s=50)
    plt.xlim(xx.min(), xx.max())
    plt.ylim(yy.min(), yy.max())
    plt.xlabel('Feature 1')
    plt.ylabel('Feature 2')
    plt.title(title)
    plt.colorbar(label='Predicted Class')

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()

    plt.close()


def plot_training_curves(history, title="Training Curves", save_path=None):
    """
    Plot training loss and accuracy curves.

    Args:
        history: Dictionary with 'loss' and optionally 'accuracy' keys
        title: Plot title
        save_path: Path to save the plot (optional)
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Loss curve
    axes[0].plot(history['loss'], label='Training Loss', linewidth=2)
    if 'val_loss' in history:
        axes[0].plot(history['val_loss'], label='Validation Loss', linewidth=2)
    axes[0].set_xlabel('Epoch')
    axes[0].set_ylabel('Loss')
    axes[0].set_title('Loss over Training')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    # Accuracy curve
    if 'accuracy' in history:
        axes[1].plot(history['accuracy'], label='Training Accuracy', linewidth=2)
        if 'val_accuracy' in history:
            axes[1].plot(history['val_accuracy'], label='Validation Accuracy', linewidth=2)
        axes[1].set_xlabel('Epoch')
        axes[1].set_ylabel('Accuracy')
        axes[1].set_title('Accuracy over Training')
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)
    else:
        axes[1].axis('off')

    plt.suptitle(title, fontsize=14, fontweight='bold')
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()

    plt.close()


def plot_comparison(quantum_results, classical_results, save_path=None):
    """
    Compare quantum and classical model performance.

    Args:
        quantum_results: Dict with quantum model metrics
        classical_results: Dict with classical model metrics
        save_path: Path to save the plot (optional)
    """
    metrics = ['accuracy', 'training_time']
    quantum_values = [quantum_results.get(m, 0) for m in metrics]
    classical_values = [classical_results.get(m, 0) for m in metrics]

    x = np.arange(len(metrics))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 6))
    bars1 = ax.bar(x - width/2, quantum_values, width, label='Quantum', alpha=0.8)
    bars2 = ax.bar(x + width/2, classical_values, width, label='Classical', alpha=0.8)

    ax.set_xlabel('Metrics')
    ax.set_ylabel('Value')
    ax.set_title('Quantum vs Classical Model Comparison')
    ax.set_xticks(x)
    ax.set_xticklabels([m.replace('_', ' ').title() for m in metrics])
    ax.legend()
    ax.grid(True, alpha=0.3, axis='y')

    # Add value labels on bars
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{height:.3f}',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3),
                        textcoords="offset points",
                        ha='center', va='bottom')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()

    plt.close()


def plot_benchmark_results(benchmark_data, save_path=None):
    """
    Plot language benchmark comparison.

    Args:
        benchmark_data: Dict with language names as keys and metrics as values
        save_path: Path to save the plot (optional)
    """
    languages = list(benchmark_data.keys())
    execution_times = [benchmark_data[lang]['execution_time'] for lang in languages]
    memory_usage = [benchmark_data[lang].get('memory_mb', 0) for lang in languages]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Execution time comparison
    colors = ['#3776ab', '#00599c', '#dea584']
    bars1 = ax1.bar(languages, execution_times, color=colors, alpha=0.8)
    ax1.set_ylabel('Execution Time (seconds)')
    ax1.set_title('Quantum Simulation Performance')
    ax1.grid(True, alpha=0.3, axis='y')

    # Add value labels
    for bar in bars1:
        height = bar.get_height()
        ax1.annotate(f'{height:.4f}s',
                     xy=(bar.get_x() + bar.get_width() / 2, height),
                     xytext=(0, 3),
                     textcoords="offset points",
                     ha='center', va='bottom')

    # Memory usage comparison
    bars2 = ax2.bar(languages, memory_usage, color=colors, alpha=0.8)
    ax2.set_ylabel('Memory Usage (MB)')
    ax2.set_title('Memory Efficiency')
    ax2.grid(True, alpha=0.3, axis='y')

    # Add value labels
    for bar in bars2:
        height = bar.get_height()
        if height > 0:
            ax2.annotate(f'{height:.1f}MB',
                         xy=(bar.get_x() + bar.get_width() / 2, height),
                         xytext=(0, 3),
                         textcoords="offset points",
                         ha='center', va='bottom')

    plt.suptitle('Language Benchmark: Python vs C++ vs Rust', fontsize=14, fontweight='bold')
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()

    plt.close()


def plot_dataset(X, y, title="Dataset Visualization", save_path=None):
    """
    Plot the dataset points.

    Args:
        X: Input features (2D)
        y: Labels
        title: Plot title
        save_path: Path to save the plot (optional)
    """
    cmap_bold = ListedColormap(['#FF0000', '#0000FF'])

    plt.figure(figsize=(8, 6))
    plt.scatter(X[:, 0], X[:, 1], c=y, cmap=cmap_bold, edgecolors='k', s=50)
    plt.xlabel('Feature 1')
    plt.ylabel('Feature 2')
    plt.title(title)
    plt.colorbar(label='Class')
    plt.grid(True, alpha=0.3)

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()

    plt.close()
