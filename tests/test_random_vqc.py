import pennylane as qml
import torch
import numpy as np
from sklearn.datasets import make_moons
from sklearn.preprocessing import MinMaxScaler
from sklearn.cluster import SpectralClustering
from sklearn.metrics import silhouette_score, adjusted_rand_score

SEED = 42
np.random.seed(SEED)
torch.manual_seed(SEED)
device = torch.device("cpu")

X, y = make_moons(n_samples=100, noise=0.1, random_state=SEED)
scaler = MinMaxScaler(feature_range=(0, np.pi))
X_scaled = scaler.fit_transform(X)
X_tensor = torch.tensor(X_scaled, dtype=torch.float32, device=device)

n_qubits = 2
dev = qml.device("default.qubit", wires=n_qubits)

def quantum_embedding(weights, x):
    for W in weights:
        for i in range(n_qubits):
            qml.RY(W[i, 0] * x[:, i] + W[i, 1], wires=i)
            qml.RZ(W[i, 2] * x[:, i], wires=i)
        if n_qubits > 1:
            for i in range(n_qubits):
                qml.CNOT(wires=[i, (i + 1) % n_qubits])

@qml.qnode(dev, interface="torch", diff_method="backprop")
def kernel_qnode(x1, x2, weights):
    quantum_embedding(weights, x1)
    qml.adjoint(quantum_embedding)(weights, x2)
    return qml.probs(wires=range(n_qubits))

def generate_kernel_matrix(X_tensor, weights):
    N = len(X_tensor)
    X1_batch = X_tensor.repeat_interleave(N, dim=0)
    X2_batch = X_tensor.repeat(N, 1)
    probs = kernel_qnode(X1_batch, X2_batch, weights)
    fids = probs[:, 0]
    return fids.reshape(N, N)

weights = torch.randn(5, n_qubits, 3, device=device, requires_grad=False) * 1.5

K_opt = generate_kernel_matrix(X_tensor, weights).numpy()
K_sparse = np.zeros_like(K_opt)
for i in range(len(K_opt)):
    indices = np.argsort(K_opt[i])[-10:]
    K_sparse[i, indices] = K_opt[i, indices]
K_sparse = np.maximum(K_sparse, K_sparse.T)

sc = SpectralClustering(n_clusters=2, affinity='precomputed', random_state=SEED)
labels = sc.fit_predict(K_sparse)

ari = adjusted_rand_score(y, labels)
print(f"Random VQC ARI: {ari:.4f}")
