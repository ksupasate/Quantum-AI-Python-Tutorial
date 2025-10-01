"""
Classical Neural Network Classifier using PyTorch.

This implements a binary classifier using:
- Feedforward neural network with 2 hidden layers
- ReLU activation functions
- Adam optimizer
- Binary cross-entropy loss
"""

import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import TensorDataset, DataLoader
import time
from sklearn.metrics import accuracy_score
from utils.data_generator import generate_concentric_circles
from utils.visualization import plot_decision_boundary, plot_training_curves


class ClassicalNN(nn.Module):
    """
    Classical feedforward neural network for binary classification.

    Args:
        input_dim: Number of input features
        hidden_dim1: Size of first hidden layer
        hidden_dim2: Size of second hidden layer
    """

    def __init__(self, input_dim=2, hidden_dim1=16, hidden_dim2=8):
        super(ClassicalNN, self).__init__()

        self.network = nn.Sequential(
            nn.Linear(input_dim, hidden_dim1),
            nn.ReLU(),
            nn.Linear(hidden_dim1, hidden_dim2),
            nn.ReLU(),
            nn.Linear(hidden_dim2, 1),
            nn.Sigmoid()
        )

    def forward(self, x):
        """Forward pass through the network."""
        return self.network(x)


class ClassicalClassifier:
    """
    Wrapper class for classical neural network classifier.

    Args:
        input_dim: Number of input features
        hidden_dim1: Size of first hidden layer
        hidden_dim2: Size of second hidden layer
        device: 'cpu' or 'cuda'
    """

    def __init__(self, input_dim=2, hidden_dim1=16, hidden_dim2=8, device='cpu'):
        self.device = torch.device(device if torch.cuda.is_available() else 'cpu')
        self.model = ClassicalNN(input_dim, hidden_dim1, hidden_dim2).to(self.device)
        self.history = {'loss': [], 'accuracy': []}

    def predict_proba(self, X):
        """
        Predict class probabilities.

        Args:
            X: Input features (numpy array)

        Returns:
            Probability of class 1
        """
        self.model.eval()
        with torch.no_grad():
            X_tensor = torch.FloatTensor(X).to(self.device)
            proba = self.model(X_tensor).cpu().numpy().flatten()
        return proba

    def predict(self, X):
        """
        Predict class labels.

        Args:
            X: Input features (numpy array)

        Returns:
            Predicted labels (0 or 1)
        """
        proba = self.predict_proba(X)
        return (proba >= 0.5).astype(int)

    def fit(self, X_train, y_train, n_epochs=100, learning_rate=0.01, batch_size=32, verbose=True):
        """
        Train the classical classifier.

        Args:
            X_train: Training features
            y_train: Training labels
            n_epochs: Number of training epochs
            learning_rate: Learning rate for optimizer
            batch_size: Batch size
            verbose: Print training progress

        Returns:
            Training history
        """
        # Prepare data
        X_tensor = torch.FloatTensor(X_train).to(self.device)
        y_tensor = torch.FloatTensor(y_train).unsqueeze(1).to(self.device)

        dataset = TensorDataset(X_tensor, y_tensor)
        dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)

        # Loss and optimizer
        criterion = nn.BCELoss()
        optimizer = optim.Adam(self.model.parameters(), lr=learning_rate)

        start_time = time.time()

        # Training loop
        for epoch in range(n_epochs):
            self.model.train()
            epoch_loss = 0.0

            for batch_X, batch_y in dataloader:
                # Forward pass
                outputs = self.model(batch_X)
                loss = criterion(outputs, batch_y)

                # Backward pass and optimization
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()

                epoch_loss += loss.item()

            # Calculate average loss
            avg_loss = epoch_loss / len(dataloader)

            # Calculate accuracy on full training set
            y_pred = self.predict(X_train)
            accuracy = accuracy_score(y_train, y_pred)

            # Store history
            self.history['loss'].append(avg_loss)
            self.history['accuracy'].append(accuracy)

            if verbose and (epoch + 1) % 10 == 0:
                print(f"Epoch {epoch + 1}/{n_epochs} - Loss: {avg_loss:.4f} - Accuracy: {accuracy:.4f}")

        training_time = time.time() - start_time

        if verbose:
            print(f"\nTraining completed in {training_time:.2f} seconds")

        return self.history

    def evaluate(self, X_test, y_test):
        """
        Evaluate the model on test data.

        Args:
            X_test: Test features
            y_test: Test labels

        Returns:
            Dictionary with evaluation metrics
        """
        y_pred = self.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)

        return {
            'accuracy': accuracy,
            'predictions': y_pred
        }

    def count_parameters(self):
        """Count the number of trainable parameters."""
        return sum(p.numel() for p in self.model.parameters() if p.requires_grad)


def main():
    """Main function to demonstrate classical classifier."""
    print("=" * 60)
    print("Classical Neural Network Classifier with PyTorch")
    print("=" * 60)

    # Generate dataset
    print("\n1. Generating concentric circles dataset...")
    X_train, X_test, y_train, y_test = generate_concentric_circles(n_samples=200, noise=0.1)
    print(f"   Training samples: {len(X_train)}, Test samples: {len(X_test)}")

    # Create classical classifier
    print("\n2. Creating Classical Classifier...")
    print(f"   - Input features: 2")
    print(f"   - Hidden layer 1: 16 neurons")
    print(f"   - Hidden layer 2: 8 neurons")
    print(f"   - Output: 1 neuron (binary classification)")

    cc = ClassicalClassifier(input_dim=2, hidden_dim1=16, hidden_dim2=8)
    print(f"   - Total parameters: {cc.count_parameters()}")

    # Train the model
    print("\n3. Training Classical Classifier...")
    start_time = time.time()
    history = cc.fit(X_train, y_train, n_epochs=100, learning_rate=0.01, batch_size=32, verbose=True)
    training_time = time.time() - start_time

    # Evaluate on test set
    print("\n4. Evaluating on test set...")
    results = cc.evaluate(X_test, y_test)
    print(f"   Test Accuracy: {results['accuracy']:.4f}")

    # Plot training curves
    print("\n5. Generating visualizations...")
    plot_training_curves(history, title="Classical Classifier Training",
                        save_path="../results/plots/classical_training_curves.png")

    # Plot decision boundary
    plot_decision_boundary(
        np.vstack([X_train, X_test]),
        np.hstack([y_train, y_test]),
        cc.predict,
        title="Classical Classifier Decision Boundary",
        save_path="../results/plots/classical_decision_boundary.png"
    )

    print("\n6. Results Summary:")
    print(f"   - Training time: {training_time:.2f}s")
    print(f"   - Test accuracy: {results['accuracy']:.4f}")
    print(f"   - Final training loss: {history['loss'][-1]:.4f}")

    print("\n" + "=" * 60)
    print("Classical classifier training completed!")
    print("=" * 60)

    return {
        'model': cc,
        'history': history,
        'results': results,
        'training_time': training_time
    }


if __name__ == "__main__":
    main()
