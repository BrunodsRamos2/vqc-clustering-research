import pennylane as qml
import torch
import numpy as np
from sklearn.datasets import make_moons
from sklearn.preprocessing import MinMaxScaler
from sklearn.neighbors import NearestNeighbors, kneighbors_graph
from sklearn.cluster import SpectralClustering
from sklearn.metrics import silhouette_score
from scipy.sparse.csgraph import shortest_path

SEED = 42
np.random.seed(SEED)
torch.manual_seed(SEED)
device = torch.device("cpu")

X, y = make_moons(n_samples=100, noise=0.1, random_state=SEED)
scaler = MinMaxScaler(feature_range=(0, np.pi))
X_scaled = scaler.fit_transform(X)
X_tensor = torch.tensor(X_scaled, dtype=torch.float32, device=device)

B = 5
# Compute Geodesic Distances
knn_graph = kneighbors_graph(X_scaled, n_neighbors=B, mode='distance', include_self=False)
geodesic_dist = shortest_path(csgraph=knn_graph, directed=False)
# replace inf with max dist
max_dist = geodesic_dist[~np.isinf(geodesic_dist)].max()
geodesic_dist[np.isinf(geodesic_dist)] = max_dist

nbrs = NearestNeighbors(n_neighbors=B+1, algorithm='ball_tree').fit(X_scaled)
distances, indices = nbrs.kneighbors(X_scaled)
N = len(X_scaled)
D = np.zeros((N, N))
for i in range(N):
    D[i, indices[i, 1:]] = 1.0
D_tensor = torch.tensor(D, dtype=torch.float32, device=device)

M_tensor = torch.tensor(geodesic_dist**2, dtype=torch.float32, device=device)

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

def umkl_cost(weights, X_data, M_data, D_data, gamma):
    K_theta = generate_kernel_matrix(X_data, weights)
    K_masked = K_theta * D_data
    col_sums = torch.sum(K_masked, dim=0) + 1e-8
    K_norm = K_masked / col_sums
    K_norm = K_norm.to(X_data.dtype)
    R = X_data - torch.matmul(K_norm, X_data)
    
    reconstruction_error = torch.mean(R**2)
    distortion = gamma * torch.mean(K_theta * M_data)
    
    return reconstruction_error + distortion, K_theta

gamma = 0.0
weights = torch.randn(5, n_qubits, 3, device=device, requires_grad=True)
weights.data *= 0.5
opt = torch.optim.Adam([weights], lr=0.01, weight_decay=0.01)

for epoch in range(150):
    opt.zero_grad()
    loss, K = umkl_cost(weights, X_tensor, M_tensor, D_tensor, gamma)
    loss.backward()
    opt.step()

K_opt = K.detach().cpu().numpy()
K_sparse = np.zeros_like(K_opt)
for i in range(len(K_opt)):
    indices = np.argsort(K_opt[i])[-10:]
    K_sparse[i, indices] = K_opt[i, indices]
K_sparse = np.maximum(K_sparse, K_sparse.T)

sc = SpectralClustering(n_clusters=2, affinity='precomputed', random_state=SEED)
labels = sc.fit_predict(K_sparse)

# measure accuracy
from sklearn.metrics import adjusted_rand_score
ari = adjusted_rand_score(y, labels)
print(f"Geodesic UMKL ARI: {ari:.4f}")
