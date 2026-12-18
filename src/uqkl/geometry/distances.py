import numpy as np
import torch
from sklearn.neighbors import NearestNeighbors, kneighbors_graph
from scipy.sparse.csgraph import shortest_path

def compute_distance_matrices(X_np, config, device):
    X_np = np.asarray(X_np, dtype=float)
    if X_np.ndim != 2 or not np.isfinite(X_np).all():
        raise ValueError("Expected a finite 2D data matrix")
    N_SAMPLES = len(X_np)
    if not 1 <= config.b_neighbors < N_SAMPLES:
        raise ValueError("Require 1 <= b_neighbors < sample count")
    if config.distance_metric not in ('euclidean', 'geodesic'):
        raise ValueError("Unknown distance metric")
    
    # 1. Matriz de Distância M
    if config.distance_metric == 'geodesic':
        # Constrói o grafo de adjacência base k-NN usando distâncias euclidianas como pesos nas arestas
        # G_{ij} = ||x_i - x_j||_2 se x_j \in N_k(x_i), senão 0
        knn_graph = kneighbors_graph(X_np, n_neighbors=config.b_neighbors, mode='distance')
        
        # Calcula os caminhos mínimos geodésicos (Dijkstra shortest path) sobre o grafo k-NN
        # geodesic_dist_{ij} = d_{G}(x_i, x_j)
        geodesic_dist = shortest_path(csgraph=knn_graph, directed=False)
        
        # Tratamento de infinitos em grafos desconexos (substitui ∞ por 2 * max_dist para evitar instabilidade)
        if np.isinf(geodesic_dist).any():
            max_dist = geodesic_dist[~np.isinf(geodesic_dist)].max()
            geodesic_dist[np.isinf(geodesic_dist)] = max_dist * 2.0
            
        # Matriz de distâncias quadráticas (usada na perda de distorção global):
        # M_{ij} = [d_{G}(x_i, x_j)]^2
        M_np = geodesic_dist**2
    else:
        # Distância Euclidiana quadrática tradicional:
        # M_{ij} = ||x_i - x_j||_2^2 = \sum_d (x_{id} - x_{jd})^2 = ||x_i||^2 + ||x_j||^2 - 2 * x_i^T * x_j
        X_sq = np.sum(X_np**2, axis=1, keepdims=True)
        M_np = X_sq + X_sq.T - 2 * np.dot(X_np, X_np.T)
        # Previne eventuais valores negativos devido a imprecisões numéricas de ponto flutuante
        M_np = np.maximum(M_np, 0.0)
        
    # 2. Matriz Indicadora de Vizinhança D
    # Identifica os vizinhos mais próximos de cada amostra (excluindo a própria amostra)
    nbrs = NearestNeighbors(n_neighbors=config.b_neighbors+1, algorithm='ball_tree').fit(X_np)
    _, indices = nbrs.kneighbors(X_np)
    D_np = np.zeros((N_SAMPLES, N_SAMPLES))
    
    # D_{ij} = 1.0 se x_j \in N_b(x_i) e i \neq j, senão 0.0
    for i in range(N_SAMPLES):
        # With duplicate points, self is not necessarily the first result.
        neighbors = indices[i][indices[i] != i][:config.b_neighbors]
        D_np[i, neighbors] = 1.0
        
    # Converte as matrizes NumPy para Tensores do PyTorch alocados no dispositivo correto (GPU/CPU)
    M_tensor = torch.tensor(M_np, device=device, dtype=torch.float32)
    D_tensor = torch.tensor(D_np, device=device, dtype=torch.float32)
    
    return M_np, D_np, M_tensor, D_tensor
