
import numpy as np

# 1. Training data
X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

Y = np.array([
    [0],
    [1],
    [1],
    [0]
])

# 2. Initialize the neural network
np.random.seed(42)

W1 = np.random.randn(2, 8) * 0.5
b1 = np.zeros((1, 8))

W2 = np.random.randn(8, 1) * 0.5
b2 = np.zeros((1, 1))

# 3. Activation function
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# 4. Training
learning_rate = 1.0
epochs = 20000

for epoch in range(epochs):

    # Forward propagation
    Z1 = X @ W1 + b1
    A1 = sigmoid(Z1)

    Z2 = A1 @ W2 + b2
    A2 = sigmoid(Z2)

    # Calculate error
    loss = np.mean((A2 - Y) ** 2)

    # Backpropagation
    m = len(X)

    dZ2 = (A2 - Y) * A2 * (1 - A2) /m
    dW2 = A1.T @ dZ2 
    db2 = np.mean(dZ2, axis=0, keepdims=True)

    dA1 = dZ2 @ W2.T
    dZ1 = dA1 * A1 * (1 - A1)

    dW1 = X.T @ dZ1 
    db1 = np.mean(dZ1, axis=0, keepdims=True)

    # Update weights
    W2 -= learning_rate * dW2
    b2 -= learning_rate * db2

    W1 -= learning_rate * dW1
    b1 -= learning_rate * db1

    if epoch % 2000 == 0:
        print(f"Epoch {epoch} | Loss: {loss:.6f}")

# 5. Test the trained network
print("\nFinal predictions:")

Z1 = X @ W1 + b1
A1 = sigmoid(Z1)
A2 = sigmoid(A1 @ W2 + b2)

for inputs, prediction in zip(X, A2):
    print(f"{inputs} => {prediction[0]:.4f}")
