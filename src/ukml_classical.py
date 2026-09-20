import numpy as np
from sklearn.cluster import SpectralClustering
from sklearn.neighbors import NearestNeighbors
from sklearn.metrics import pairwise_distances

def compute_rbf_kernels(X, gammas=None):
    """
    Gera um dicionário de M matrizes de kernel RBF clássicas K_m(x_i, x_j) = exp(-gamma * ||x_i - x_j||^2).
    """
    if gammas is None:
        gammas = [2**p for p in range(-6, 7)]  # 13 valores de gamma
    
    sq_dists = pairwise_distances(X, metric='sqeuclidean')
    kernels = []
    for g in gammas:
        K_m = np.exp(-g * sq_dists)
        kernels.append(K_m)
    return np.array(kernels)  # Shape: (M, N, N)

from sklearn.metrics import adjusted_rand_score

def train_classical_ukml(X, n_clusters=2, b_neighbors=5, gamma_dist=0.1, lambda_reg=0.01, epochs=100, lr=0.01, seed=42, y_true=None):
    """
    Algoritmo UKML Clássico Original (Zhuang, Tsang & Hoi, ACML 2011) com rastreamento de convergência de perdas e ARI.
    """
    np.random.seed(seed)
    N, D_dim = X.shape
    
    # 1. Matriz M de Distância Euclidiana ao Quadrado M_{ij} = ||x_i - x_j||^2
    M_euc = pairwise_distances(X, metric='sqeuclidean')
    
    # 2. Matriz Indicadora D (k-NN no espaço Euclidiano)
    nbrs = NearestNeighbors(n_neighbors=b_neighbors+1, algorithm='ball_tree').fit(X)
    _, indices = nbrs.kneighbors(X)
    D = np.zeros((N, N))
    for i in range(N):
        D[i, indices[i, 1:]] = 1.0
        
    # 3. Dicionário de Kernels RBF Base (M kernels)
    kernels = compute_rbf_kernels(X)
    M_num_kernels = len(kernels)
    
    # Inicialização uniforme dos logits de mu no simplex
    mu_logits = np.zeros(M_num_kernels, dtype=np.float64)
    
    def get_mu(logits):
        e = np.exp(logits - np.max(logits))
        return e / np.sum(e)
    
    history = {'loss': [], 'rec': [], 'dist': [], 'ari': [], 'epochs': []}
    
    for epoch in range(epochs):
        mu = get_mu(mu_logits)
        K_mu = np.sum(mu[:, None, None] * kernels, axis=0)  # (N, N)
        
        # 4. Cálculo da Função de Custo Clássica (Equação do Artigo)
        K_masked = K_mu * D
        R = X - np.dot(K_masked, X)
        J_rec = 0.5 * np.sum(R**2)
        J_dist = gamma_dist * np.sum(K_mu * M_euc)
        J_reg = 0.5 * lambda_reg * np.sum(mu**2)
        
        loss = J_rec + J_dist + J_reg
        
        history['loss'].append(loss)
        history['rec'].append(J_rec)
        history['dist'].append(J_dist)
        history['epochs'].append(epoch + 1)
        
        if y_true is not None and ((epoch + 1) % 5 == 0 or epoch == 0 or epoch == epochs - 1):
            sc_tmp = SpectralClustering(n_clusters=n_clusters, affinity='precomputed', random_state=seed)
            labels_tmp = sc_tmp.fit_predict(K_mu)
            history['ari'].append(adjusted_rand_score(y_true, labels_tmp))
        
        # 5. Gradientes em relação às matrizes de kernel e aos logits
        dJ_rec_dK = - np.dot(R, X.T) * D
        dJ_dist_dK = gamma_dist * M_euc
        dJ_dK = dJ_rec_dK + dJ_dist_dK  # (N, N)
        
        grad_mu = np.zeros(M_num_kernels)
        for m in range(M_num_kernels):
            grad_mu[m] = np.sum(dJ_dK * kernels[m]) + lambda_reg * mu[m]
            
        grad_logits = mu * grad_mu - mu * np.sum(mu * grad_mu)
        
        mu_logits -= lr * grad_logits

    mu_opt = get_mu(mu_logits)
    K_opt = np.sum(mu_opt[:, None, None] * kernels, axis=0)
    
    sc = SpectralClustering(n_clusters=n_clusters, affinity='precomputed', random_state=seed)
    labels_pred = sc.fit_predict(K_opt)
    
    return labels_pred, K_opt, mu_opt, history
