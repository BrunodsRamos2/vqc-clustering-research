import pennylane as qml
import torch
import time

dev = qml.device("default.qubit", wires=2)
n_qubits = 2

def entanglement_layer(W, n_qubits):
    for i in range(n_qubits):
        qml.Rot(W[i,0], W[i,1], W[i,2], wires=i)
    for i in range(n_qubits):
        qml.CNOT(wires=[i, (i + 1) % n_qubits])

def quantum_embedding(weights, x):
    for W in weights:
        qml.AngleEmbedding(features=x, wires=range(n_qubits), rotation='X')
        entanglement_layer(W, n_qubits)

# Use backprop (native PyTorch)
@qml.qnode(dev, interface="torch", diff_method="backprop")
def kernel_qnode(x1, x2, weights):
    quantum_embedding(weights, x1)
    qml.adjoint(quantum_embedding)(weights, x2)
    return qml.probs(wires=range(n_qubits))

weights = torch.randn(3, n_qubits, 3, device='cuda', requires_grad=True)
X1 = torch.rand(10000, 2, device='cuda')
X2 = torch.rand(10000, 2, device='cuda')

try:
    print("Testing default.qubit (PyTorch Native GPU) with 10000 broadcasting...")
    start = time.time()
    res = kernel_qnode(X1, X2, weights)
    print("Result shape:", res.shape)
    loss = torch.sum(res)
    loss.backward()
    print("Gradients ok!", weights.grad is not None)
    print("Time:", time.time() - start)
except Exception as e:
    print("Failed:", e)
