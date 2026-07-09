import pennylane as qml
import autograd.numpy as anp
from pennylane import numpy as np

dev = qml.device("default.qubit", wires=1)

@qml.qnode(dev, interface="autograd")
def kernel_qnode(x1, x2, weights):
    qml.RY(weights[0] * x1, wires=0)
    qml.adjoint(qml.RY)(weights[0] * x2, wires=0)
    return qml.probs(wires=[0])

def generate_kernel_matrix(X, weights):
    N = len(X)
    rows = []
    for i in range(N):
        row = []
        for j in range(N):
            if j < i:
                row.append(rows[j][i])
            else:
                fid = kernel_qnode(X[i], X[j], weights)[0]
                row.append(fid)
        rows.append(anp.stack(row))
    return anp.stack(rows)

X = np.array([0.1, 0.2, 0.3])
weights = np.array([0.5], requires_grad=True)

def cost(w):
    K = generate_kernel_matrix(X, w)
    return anp.sum(K)

grad_fn = qml.grad(cost)
print("Grad:", grad_fn(weights))
