import nbformat as nbf

nb = nbf.v4.new_notebook()

# Cell 1: Configurações Globais
cell_1 = """# ==========================================
# PAINEL DE CONTROLE GERAL DO EXPERIMENTO
# ==========================================

# 1. ESCOLHA DO DATASET
# Opções: 'moons' ou 'circles'
DATASET_NAME = 'circles'  
N_SAMPLES = 200
NOISE = 0.05

# 2. ESCOLHA DA MÉTRICA DE DISTÂNCIA
# Opções: 'geodesic' (Recomendado) ou 'euclidean'
DISTANCE_METRIC = 'geodesic'  

# 3. HIPERPARÂMETROS DA REDE QUÂNTICA E UMKL
N_QUBITS = 2
LAYERS = 5
B_NEIGHBORS = 5           # Tamanho da vizinhança local (k-NN)
GAMMA = 1.0               # Força da Punição de Distância (0.0 a 1.0)
LEARNING_RATE = 0.01      # Taxa de aprendizado do Adam
WEIGHT_DECAY = 0.01       # Regularização L2 dos pesos
EPOCHS = 150              # Número de épocas de treinamento
SEED = 42                 # Semente para reprodutibilidade

# 4. CONFIGURAÇÕES EXTRAS
USE_SPARSIFICATION = False # Zera fidelidades fracas antes do Spectral Clustering (Necessário se usar Euclidean)
GRID_RESOLUTION = 60      # Resolução do gráfico de calor do SVM (quanto maior, mais liso e mais demorado)
"""

# Cell 2: Imports
cell_2 = """import pennylane as qml
import torch
import numpy as np
import matplotlib.pyplot as plt
from sklearn import preprocessing
from sklearn.datasets import make_moons, make_circles
from sklearn.neighbors import NearestNeighbors, kneighbors_graph
from sklearn.cluster import SpectralClustering
from sklearn.svm import SVC
from sklearn.metrics import silhouette_score, adjusted_rand_score
from scipy.sparse.csgraph import shortest_path
import time

# Configurando Sementes e Device
np.random.seed(SEED)
torch.manual_seed(SEED)
device = torch.device("cpu") # Mantido em CPU para otimização de matrizes com PennyLane
print(f"Dispositivo PyTorch: {device}")"""

# Cell 3: Data Generation and Matrices
cell_3 = """# ==========================================
# GERAÇÃO DE DADOS E MATRIZES CLÁSSICAS
# ==========================================

# 1. Carregando os Dados
if DATASET_NAME == 'moons':
    X_raw, y_true = make_moons(n_samples=N_SAMPLES, noise=NOISE, random_state=SEED)
elif DATASET_NAME == 'circles':
    X_raw, y_true = make_circles(n_samples=N_SAMPLES, noise=NOISE, factor=0.5, random_state=SEED)
else:
    raise ValueError("Dataset inválido!")

scaler = preprocessing.MinMaxScaler(feature_range=(0, np.pi))
X_np = scaler.fit_transform(X_raw)

# 2. Matriz de Distância M
if DISTANCE_METRIC == 'geodesic':
    knn_graph = kneighbors_graph(X_np, n_neighbors=B_NEIGHBORS, mode='distance')
    geodesic_dist = shortest_path(csgraph=knn_graph, directed=False)
    max_dist = geodesic_dist[~np.isinf(geodesic_dist)].max()
    geodesic_dist[np.isinf(geodesic_dist)] = max_dist * 2.0
    M_np = geodesic_dist**2
else:
    X_sq = np.sum(X_np**2, axis=1, keepdims=True)
    M_np = X_sq + X_sq.T - 2 * np.dot(X_np, X_np.T)
    M_np = np.maximum(M_np, 0.0)

# 3. Matriz Indicadora D
nbrs = NearestNeighbors(n_neighbors=B_NEIGHBORS+1, algorithm='ball_tree').fit(X_np)
distances, indices = nbrs.kneighbors(X_np)
D_np = np.zeros((N_SAMPLES, N_SAMPLES))
for i in range(N_SAMPLES):
    D_np[i, indices[i, 1:]] = 1.0

# 4. Migração para PyTorch
X_tensor = torch.tensor(X_np, device=device, dtype=torch.float32)
M_tensor = torch.tensor(M_np, device=device, dtype=torch.float32)
D_tensor = torch.tensor(D_np, device=device, dtype=torch.float32)

# Plot Visualização Inicial
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
axes[0].scatter(X_np[:, 0], X_np[:, 1], c=y_true, cmap='coolwarm', edgecolors='white')
axes[0].set_title(f"Dataset: {DATASET_NAME.capitalize()}")
im1 = axes[1].imshow(M_np, cmap='viridis')
axes[1].set_title(f"Distância M ({DISTANCE_METRIC.capitalize()})")
plt.colorbar(im1, ax=axes[1])
im2 = axes[2].imshow(D_np, cmap='binary')
axes[2].set_title("Vizinhança D (k-NN)")
plt.colorbar(im2, ax=axes[2])
plt.show()"""

# Cell 4: Quantum Circuit and Cost
cell_4 = """# ==========================================
# CIRCUITO QUÂNTICO E FUNÇÃO DE CUSTO UMKL
# ==========================================

dev = qml.device("default.qubit", wires=N_QUBITS)

def quantum_embedding(weights, x):
    for W in weights:
        for i in range(N_QUBITS):
            qml.RY(W[i, 0] * x[:, i] + W[i, 1], wires=i)
            qml.RZ(W[i, 2] * x[:, i], wires=i)
        if N_QUBITS > 1:
            for i in range(N_QUBITS):
                qml.CNOT(wires=[i, (i + 1) % N_QUBITS])

@qml.qnode(dev, interface="torch", diff_method="backprop")
def kernel_qnode(x1, x2, weights):
    quantum_embedding(weights, x1)
    qml.adjoint(quantum_embedding)(weights, x2)
    return qml.probs(wires=range(N_QUBITS))

def generate_kernel_matrix(X_data, weights):
    N = len(X_data)
    X1_batch = X_data.repeat_interleave(N, dim=0)
    X2_batch = X_data.repeat(N, 1)
    probs = kernel_qnode(X1_batch, X2_batch, weights)
    return probs[:, 0].reshape(N, N)

def umkl_cost(weights, X_data, M_data, D_data):
    K_theta = generate_kernel_matrix(X_data, weights)
    
    K_masked = K_theta * D_data
    col_sums = torch.sum(K_masked, dim=0) + 1e-8
    K_norm = K_masked / col_sums
    
    K_norm = K_norm.to(X_data.dtype)
    
    R = X_data - torch.matmul(K_norm, X_data)
    reconstruction_error = torch.mean(R**2)
    distortion = GAMMA * torch.mean(K_theta * M_data)
    
    return reconstruction_error + distortion, reconstruction_error, distortion, K_theta"""

# Cell 5: Training Loop
cell_5 = """# ==========================================
# TREINAMENTO DO CIRCUITO
# ==========================================

torch.manual_seed(SEED)
weights = torch.randn(LAYERS, N_QUBITS, 3, device=device, requires_grad=True)
weights.data *= 0.5 

opt = torch.optim.Adam([weights], lr=LEARNING_RATE, weight_decay=WEIGHT_DECAY)

history_loss = []
history_rec = []
history_dist = []

print("Iniciando treinamento UMKL...")
start_time = time.time()

for epoch in range(EPOCHS):
    opt.zero_grad()
    loss, rec, dist, K_tensor = umkl_cost(weights, X_tensor, M_tensor, D_tensor)
    loss.backward()
    opt.step()
    
    history_loss.append(loss.item())
    history_rec.append(rec.item())
    history_dist.append(dist.item())
    
    if (epoch + 1) % 10 == 0 or epoch == 0:
        print(f"Epoch {epoch+1}/{EPOCHS} | Loss: {loss.item():.4f} | Rec: {rec.item():.4f} | Dist: {dist.item():.4f}")

end_time = time.time()
print(f"\\nTreinamento finalizado em {end_time - start_time:.2f} segundos!")

# Plot Histórico
plt.figure(figsize=(10, 4))
plt.plot(history_loss, label='Custo Total')
plt.plot(history_rec, label='Erro Reconstrução')
plt.plot(history_dist, label='Distorção M')
plt.title("Histórico de Treinamento UMKL")
plt.xlabel("Épocas")
plt.legend()
plt.grid(True)
plt.show()

# Extrai a matriz K treinada
K_opt = K_tensor.detach().cpu().numpy()"""

# Cell 6: Spectral Clustering
cell_6 = """# ==========================================
# SPECTRAL CLUSTERING
# ==========================================

# Sparsificação (Opcional, mas crucial se M for Euclidiano)
if USE_SPARSIFICATION:
    K_final = np.zeros_like(K_opt)
    for i in range(len(K_opt)):
        indices = np.argsort(K_opt[i])[-10:]
        K_final[i, indices] = K_opt[i, indices]
    K_final = np.maximum(K_final, K_final.T)
    print("Matriz sparsificada aplicada.")
else:
    K_final = K_opt
    print("Matriz K_opt pura aplicada.")

sc = SpectralClustering(n_clusters=2, affinity='precomputed', random_state=SEED)
labels_pred = sc.fit_predict(K_final)

ari = adjusted_rand_score(y_true, labels_pred)
sil = silhouette_score(X_np, labels_pred)

print(f"Adjusted Rand Index (ARI): {ari:.4f} (1.0 é perfeito)")
print(f"Silhouette Score: {sil:.4f}")"""

# Cell 7: SVM Boundary
cell_7 = """# ==========================================
# SVM E FRONTEIRA DE DECISÃO GLOBAL
# ==========================================

svm = SVC(kernel='precomputed')
svm.fit(K_opt, labels_pred)

# Gerando Grade para o Gráfico
x_min, x_max = X_np[:, 0].min() - 0.2, X_np[:, 0].max() + 0.2
y_min, y_max = X_np[:, 1].min() - 0.2, X_np[:, 1].max() + 0.2
xx, yy = np.meshgrid(np.linspace(x_min, x_max, GRID_RESOLUTION),
                     np.linspace(y_min, y_max, GRID_RESOLUTION))

grid_pts = np.c_[xx.ravel(), yy.ravel()]
grid_pts_tensor = torch.tensor(grid_pts, dtype=torch.float32, device=device)
N_grid = len(grid_pts_tensor)

print(f"Calculando Kernel para a grade ({N_grid} pontos)...")
start_grid = time.time()

# Otimizado com Broadcasting
grid_batch = grid_pts_tensor.repeat_interleave(N_SAMPLES, dim=0)
data_batch = X_tensor.repeat(N_grid, 1)

with torch.no_grad():
    probs_grid = kernel_qnode(grid_batch, data_batch, weights)
    
K_grid = probs_grid[:, 0].reshape(N_grid, N_SAMPLES).cpu().numpy()
Z = svm.predict(K_grid).reshape(xx.shape)

print(f"Cálculo concluído em {time.time() - start_grid:.2f}s")

# Plot Final
fig, ax = plt.subplots(1, 2, figsize=(16, 6))

ax[0].scatter(X_np[:, 0], X_np[:, 1], c=labels_pred, cmap='coolwarm', edgecolors='white', s=50)
ax[0].set_title(f"Spectral Clustering Output\\n(ARI: {ari:.4f})")
ax[0].set_facecolor('#1a1a24')

ax[1].contourf(xx, yy, Z, cmap='coolwarm', alpha=0.3, levels=1)
ax[1].scatter(X_np[:, 0], X_np[:, 1], c=labels_pred, cmap='coolwarm', edgecolors='white', s=50)
ax[1].set_title("SVM Decision Boundary\\n(Quantum Kernel)")
ax[1].set_facecolor('#1a1a24')

plt.tight_layout()
plt.show()"""

nb['cells'] = [
    nbf.v4.new_code_cell(cell_1),
    nbf.v4.new_code_cell(cell_2),
    nbf.v4.new_code_cell(cell_3),
    nbf.v4.new_code_cell(cell_4),
    nbf.v4.new_code_cell(cell_5),
    nbf.v4.new_code_cell(cell_6),
    nbf.v4.new_code_cell(cell_7),
]

with open('umkl_consolidado.ipynb', 'w') as f:
    nbf.write(nb, f)
