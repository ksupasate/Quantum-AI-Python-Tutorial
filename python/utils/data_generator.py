"""
Data generation utilities for Quantum vs Classical AI comparison.
Generates synthetic datasets for binary classification tasks.
"""

import numpy as np
from sklearn.datasets import make_circles, make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def generate_concentric_circles(n_samples=200, noise=0.1, random_state=42):
    """
    Generate concentric circles dataset for binary classification.

    Args:
        n_samples: Total number of samples
        noise: Standard deviation of Gaussian noise
        random_state: Random seed for reproducibility

    Returns:
        X_train, X_test, y_train, y_test: Train/test splits
    """
    X, y = make_circles(n_samples=n_samples, noise=noise, random_state=random_state, factor=0.5)

    # Normalize the data
    scaler = StandardScaler()
    X = scaler.fit_transform(X)

    # Split into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=random_state, stratify=y
    )

    return X_train, X_test, y_train, y_test


def generate_moons(n_samples=200, noise=0.1, random_state=42):
    """
    Generate two interleaving half circles dataset.

    Args:
        n_samples: Total number of samples
        noise: Standard deviation of Gaussian noise
        random_state: Random seed for reproducibility

    Returns:
        X_train, X_test, y_train, y_test: Train/test splits
    """
    X, y = make_moons(n_samples=n_samples, noise=noise, random_state=random_state)

    # Normalize the data
    scaler = StandardScaler()
    X = scaler.fit_transform(X)

    # Split into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=random_state, stratify=y
    )

    return X_train, X_test, y_train, y_test


def generate_custom_dataset(n_samples=200, dataset_type='circles', noise=0.1, random_state=42):
    """
    Unified function to generate different types of datasets.

    Args:
        n_samples: Total number of samples
        dataset_type: Type of dataset ('circles', 'moons')
        noise: Standard deviation of Gaussian noise
        random_state: Random seed for reproducibility

    Returns:
        X_train, X_test, y_train, y_test: Train/test splits
    """
    if dataset_type == 'circles':
        return generate_concentric_circles(n_samples, noise, random_state)
    elif dataset_type == 'moons':
        return generate_moons(n_samples, noise, random_state)
    else:
        raise ValueError(f"Unknown dataset type: {dataset_type}")


def get_mesh_grid(X, margin=0.5, step=0.02):
    """
    Create a mesh grid for decision boundary visualization.

    Args:
        X: Input features (2D)
        margin: Margin around data points
        step: Grid step size

    Returns:
        xx, yy: Mesh grid arrays
        grid_points: Flattened grid points for prediction
    """
    x_min, x_max = X[:, 0].min() - margin, X[:, 0].max() + margin
    y_min, y_max = X[:, 1].min() - margin, X[:, 1].max() + margin

    xx, yy = np.meshgrid(
        np.arange(x_min, x_max, step),
        np.arange(y_min, y_max, step)
    )

    grid_points = np.c_[xx.ravel(), yy.ravel()]

    return xx, yy, grid_points


if __name__ == "__main__":
    # Test data generation
    print("Testing data generation...")
    X_train, X_test, y_train, y_test = generate_concentric_circles(n_samples=200)

    print(f"Training set: X_train shape = {X_train.shape}, y_train shape = {y_train.shape}")
    print(f"Test set: X_test shape = {X_test.shape}, y_test shape = {y_test.shape}")
    print(f"Class distribution (train): {np.bincount(y_train)}")
    print(f"Class distribution (test): {np.bincount(y_test)}")
