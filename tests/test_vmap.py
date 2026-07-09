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

@qml.qnode(dev, interface="torch")
def kernel_qnode(x1, x2, weights):
    quantum_embedding(weights, x1)
    qml.adjoint(quantum_embedding)(weights, x2)
    return qml.probs(wires=range(n_qubits))

# Try torch.vmap
from torch.func import vmap

batched_qnode = vmap(kernel_qnode, in_dims=(0, 0, None))

weights = torch.randn(3, n_qubits, 3, requires_grad=True)
X1 = torch.rand(10, 2)
X2 = torch.rand(10, 2)

try:
    print("Testing vmap...")
    start = time.time()
    res = batched_qnode(X1, X2, weights)
    print("vmap Result shape:", res.shape)
    loss = torch.sum(res)
    loss.backward()
    print("vmap Gradients ok!", weights.grad is not None)
    print("Time:", time.time() - start)
except Exception as e:
    print("vmap failed:", e)

