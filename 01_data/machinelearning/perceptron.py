import numpy as np


class PerceptronLayer:
    """Couche de perceptrons simples entrainée par la règle de perceptron"""

    def __init__(self, n_features: int, n_outputs: int) -> None:
        self.weights = np.zeros((n_features, n_outputs))
        self.bias = np.zeros(n_outputs)

    def forward(self, X: np.ndarray) -> np.ndarray:
        """Calculer les prédictions binaires"""
        z = X @ self.weights + self.bias
        return (z >= 0).astype(int)

    def train(
        self, X: np.ndarray, y: np.ndarray, lr: float = 0.1, epochs: int = 30
    ) -> None:
        for i in enumerate(range(epochs)):
            preds = self.forward(X)
            err = y - preds
            self.weights += lr * (X.T @ err)
            self.bias += lr * err.sum(axis=0)
            print(f"{i} : {err}")


if __name__ == "__main__":
    X_gates = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y_and = np.array([[0], [0], [0], [1]])
    y_or = np.array([[0], [1], [1], [1]])

    and_layer = PerceptronLayer(2, 1)
    and_layer.train(X_gates, y_and)
    print("Predictions AND :", and_layer.forward(X_gates).ravel())

    or_layer = PerceptronLayer(2, 1)
    or_layer.train(X_gates, y_or)
    print("Predictions OR :", or_layer.forward(X_gates).ravel())
