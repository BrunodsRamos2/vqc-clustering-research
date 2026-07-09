#!/usr/bin/env python
# coding: utf-8

# # Unsupervised VQC Kernel Training with UMKL Cost
# This notebook demonstrates how to train a Variational Quantum Circuit (VQC) in an unsupervised manner using the Unsupervised Multiple Kernel Learning (UMKL) cost function, and then use the resulting Quantum Kernel for Spectral Clustering.

# ## 1. Imports and Configurations

# In[ ]:


import pennylane as qml
import autograd.numpy as anp
import matplotlib.pyplot as plt
from pennylane import numpy as np
from pennylane.optimize import AdamOptimizer
from sklearn import preprocessing
from sklearn.datasets import make_moons
from sklearn.cluster import SpectralClustering
from sklearn.neighbors import NearestNeighbors
from sklearn.metrics import silhouette_score

SEED = 42
np.random.seed(SEED)
plt.style.use('dark_background')


# ## 2. Dataset Setup and Classical Matrices ($M$ and $D$)
# 
# Antes de iniciarmos o circuito quântico, precisamos pré-computar as matrizes de apoio clássicas do algoritmo UMKL: a matriz de distâncias ($M$) e a matriz indicadora de vizinhança ($D$).
# 
# ### Matriz de Distância ($M$)
# A matriz de distância Euclidiana ao quadrado no espaço original. 
# $$ M_{ij} = x_i^T x_i + x_j^T x_j - 2 x_i^T x_j $$
# 
# ### Matriz Indicadora de Vizinhança ($D$)
# Uma matriz binária $D \in \{0,1\}^{n \times n}$ onde cada linha $i$ possui o valor 1 exatamente nas colunas $j$ correspondentes aos $B$ vizinhos mais próximos de $x_i$, e 0 no restante.

# In[3]:


def get_moons_data(n_samples=200, noise=0.08):
    X_raw, y = make_moons(n_samples=n_samples, noise=noise, random_state=SEED)
    scaler = preprocessing.MinMaxScaler(feature_range=(0, np.pi))
    X_scaled = scaler.fit_transform(X_raw)
    return X_scaled, y

X, y_true = get_moons_data(n_samples=100) # Reduced sample size for faster quantum simulation

# Calculate Distance Matrix M
X_sq = np.sum(X**2, axis=1, keepdims=True)
M = X_sq + X_sq.T - 2 * np.dot(X, X.T)
M = np.maximum(M, 0.0)

# Calculate Binary Indicator Matrix D (B-nearest neighbors)
B = 5 # Number of neighbors
nbrs = NearestNeighbors(n_neighbors=B+1, algorithm='ball_tree').fit(X)
distances, indices = nbrs.kneighbors(X)

D = np.zeros((len(X), len(X)))
for i in range(len(X)):
    D[i, indices[i, :]] = 1.0
D = np.array(D, requires_grad=False)
M = np.array(M, requires_grad=False)

fig, axes = plt.subplots(1, 3, figsize=(18, 5))
axes[0].scatter(X[:, 0], X[:, 1], c=y_true, cmap='coolwarm', edgecolors='white')
axes[0].set_title("Moons Dataset")
im1 = axes[1].imshow(M, cmap='viridis')
axes[1].set_title("Distance Matrix M")
plt.colorbar(im1, ax=axes[1])
im2 = axes[2].imshow(D, cmap='binary')
axes[2].set_title("Indicator Matrix D")
plt.colorbar(im2, ax=axes[2])
plt.show()


# ## 3. Quantum Kernel (VQC) Setup
# 
# Aqui nós criamos o nosso Quantum Kernel utilizando o **Data Re-uploading Circuit**. A matriz de Kernel completa gerada, $K(\theta)$, depende dos parâmetros do VQC.
# 
# ### Matriz de Kernel Quântico ($K$)
# Para cada par de instâncias de dados $x_i$ e $x_j$, calculamos a fidelidade (probabilidade do estado $|0\dots0\rangle$) após embeddar $x_i$ e reverter o circuito com $x_j$:
# $$ K_{ij}(\theta) = |\langle \psi(x_i, \theta) | \psi(x_j, \theta) \rangle|^2 $$

# In[7]:


n_qubits = 2
dev = qml.device("lightning.qubit", wires=n_qubits)

def entanglement_layer(W, n_qubits):
    for i in range(n_qubits):
        qml.Rot(W[i,0], W[i,1], W[i,2], wires=i)
    if n_qubits > 1:
        for i in range(n_qubits):
            qml.CNOT(wires=[i, (i + 1) % n_qubits])

def quantum_embedding(weights, x):
    for W in weights:
        qml.AngleEmbedding(features=x, wires=range(n_qubits), rotation='X')
        entanglement_layer(W, n_qubits)

@qml.qnode(dev, interface="autograd")
def kernel_qnode(x1, x2, weights):
    quantum_embedding(weights, x1)
    qml.adjoint(quantum_embedding)(weights, x2)
    return qml.probs(wires=range(n_qubits))

def generate_kernel_matrix(X, weights):
    N = len(X)
    rows = []
    for i in range(N):
        row = []
        for j in range(N):
            # Aproveita a simetria para poupar simulações
            if j < i:
                row.append(rows[j][i])
            else:
                fid = kernel_qnode(X[i], X[j], weights)[0]
                row.append(fid)
        # Empilha a linha de forma diferenciável
        rows.append(anp.stack(row))
    # Empilha a matriz inteira
    return anp.stack(rows)


# ## 4. UMKL Cost Function
# 
# A função objetivo que dita o treinamento do circuito quântico é adaptada diretamente da métrica UMKL. Ela une um erro de reconstrução local com uma penalidade de distorção de localidade:
# 
# $$ \min_{\theta} \mathcal{J}(\theta) = \underbrace{\frac{1}{2} \| X(I - K(\theta) \circ D) \|_F^2}_{\text{Erro de Reconstrução}} + \underbrace{\gamma \cdot \text{tr}(K(\theta) \circ D \circ M)}_{\text{Distorção de Localidade}} $$
# 
# Onde:
# - $X$: Matriz de dados reais.
# - $\circ$: Produto de Hadamard (multiplicação elemento a elemento).
# - $\| \cdot \|_F^2$: Norma de Frobenius ao quadrado.
# - $\gamma$: Fator de penalização para distâncias ($M$).

# In[5]:


gamma = 0.1 # Weight of locality distortion penalty

def umkl_cost(weights, X_data, M_data, D_data):
    # 1. K(	heta)
    K_theta = generate_kernel_matrix(X_data, weights)

    # 2. Mascara do Kernel com K-NN -> K_masked = K \circ D
    K_masked = K_theta * D_data

    # Normalizamos as colunas para que somem 1, ajudando a estabilizar a reconstrução afim.
    col_sums = anp.sum(K_masked, axis=0) + 1e-8
    K_norm = K_masked / col_sums

    # 3. Erro de Reconstrução Local
    # R = X - X(K \circ D)
    R = X_data - anp.dot(K_norm, X_data)
    reconstruction_error = 0.5 * anp.sum(R**2)

    # 4. Distorção de Localidade
    # tr(K \circ D \circ M) = sum_{ij} (K_masked_{ij} * M_{ij})
    distortion = gamma * anp.sum(K_masked * M_data)

    return reconstruction_error + distortion


# ## 5. Unsupervised Training Loop
# 
# Treinamento Não Supervisionado do VQC: O circuito ajusta seus parâmetros de emaranhamento para reconfigurar $K(\theta)$ até convergir na função objetivo.

# In[ ]:


epochs = 15
weights = 0.1 * np.random.randn(3, n_qubits, 3, requires_grad=True)
opt = AdamOptimizer(0.05)

print("--- Starting Unsupervised Quantum Kernel Training ---")
history = []
for i in range(epochs):
    weights = opt.step(lambda w: umkl_cost(w, X, M, D), weights)

    loss = umkl_cost(weights, X, M, D)
    history.append(loss)
    print(f"Epoch {i+1:02d} | UMKL Cost: {loss:.4f}")

plt.figure(figsize=(6,4))
plt.plot(history, color='#00ffcc')
plt.title("UMKL Training Loss")
plt.xlabel("Epoch")
plt.ylabel("Cost")
plt.show()


# ## 6. Spectral Clustering with Optimized Quantum Kernel
# 
# Após rodar o VQC, obtemos a matriz de Kernel otimizada $K(\theta^*)$. 
# 
# O **Spectral Clustering** transforma a matriz de Kernel em um espaço espectral usando as matrizes Laplacianas (por exemplo, a simétrica $L_{sym} = I - D_{grau}^{-1/2} K D_{grau}^{-1/2}$). O algoritmo extrai os autovetores e agrupa os pontos utilizando K-means na projeção espectral.

# In[ ]:


# Gerando Kernel Otimizado
K_opt = generate_kernel_matrix(X, weights)

# Standard Spectral Clustering usando a Kernel matrix Otimizada Quanticamente (affinity='precomputed')
sc = SpectralClustering(n_clusters=2, affinity='precomputed', random_state=SEED)
labels_pred = sc.fit_predict(K_opt)

sil_score = silhouette_score(X, labels_pred)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Matriz do Quantum Kernel Aprendido
im = axes[0].imshow(K_opt, cmap='viridis')
axes[0].set_title("Learned Quantum Kernel Matrix $K(\theta^*)$")
plt.colorbar(im, ax=axes[0])

# Gráfico de Clusters com Silhouette
axes[1].scatter(X[:, 0], X[:, 1], c=labels_pred, cmap='coolwarm', edgecolors='white')
axes[1].set_title(f"Spectral Clustering Output (Silhouette: {sil_score:.4f})")

plt.show()

