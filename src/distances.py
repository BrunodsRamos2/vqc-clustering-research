import numpy as np
import torch
from sklearn.neighbors import NearestNeighbors, kneighbors_graph
from scipy.sparse.csgraph import shortest_path

def compute_distance_matrices(X_np, config, device):
    N_SAMPLES = len(X_np)
    
    # Matriz de Distância M
    if config.distance_metric == 'geodesic':
        knn_graph = kneighbors_graph(X_np, n_neighbors=config.b_neighbors, mode='distance')
        geodesic_dist = shortest_path(csgraph=knn_graph, directed=False)
        # Lida com infs caso o grafo seja desconexo
        if np.isinf(geodesic_dist).any():
            max_dist = geodesic_dist[~np.isinf(geodesic_dist)].max()
            geodesic_dist[np.isinf(geodesic_dist)] = max_dist * 2.0
        M_np = geodesic_dist**2
    else:
        # Euclidean
        X_sq = np.sum(X_np**2, axis=1, keepdims=True)
        M_np = X_sq + X_sq.T - 2 * np.dot(X_np, X_np.T)
        M_np = np.maximum(M_np, 0.0)
        
    # Matriz Indicadora D
    nbrs = NearestNeighbors(n_neighbors=config.b_neighbors+1, algorithm='ball_tree').fit(X_np)
    distances, indices = nbrs.kneighbors(X_np)
    D_np = np.zeros((N_SAMPLES, N_SAMPLES))
    for i in range(N_SAMPLES):
        D_np[i, indices[i, 1:]] = 1.0
        
    M_tensor = torch.tensor(M_np, device=device, dtype=torch.float32)
    D_tensor = torch.tensor(D_np, device=device, dtype=torch.float32)
    
    return M_np, D_np, M_tensor, D_tensor
