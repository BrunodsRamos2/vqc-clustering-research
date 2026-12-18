"""Classical clustering controls shared by experiment runners."""
import numpy as np


def geodesic_affinity(squared_distances):
    M = np.asarray(squared_distances, dtype=float)
    if M.ndim != 2 or M.shape[0] != M.shape[1] or not np.isfinite(M).all():
        raise ValueError("Expected a finite square distance matrix")
    if (M < 0).any() or not np.allclose(M, M.T):
        raise ValueError("Distances must be nonnegative and symmetric")
    positive = np.sqrt(M[np.triu_indices_from(M, k=1)])
    positive = positive[positive > 0]
    sigma = float(np.median(positive)) if positive.size else 1.0
    return np.exp(-M / (2 * sigma**2)), sigma


def kernel_kmeans(K, n_clusters, seed=42, n_init=10, max_iter=200):
    """Lloyd updates using squared distances to RKHS cluster centroids."""
    K = np.asarray(K, dtype=float)
    if K.ndim != 2 or K.shape[0] != K.shape[1] or not np.isfinite(K).all():
        raise ValueError("Expected a finite square kernel matrix")
    if not np.allclose(K, K.T):
        raise ValueError("Kernel must be symmetric")
    if n_init < 1 or max_iter < 1:
        raise ValueError("n_init and max_iter must be positive")
    N = len(K)
    if not 1 <= n_clusters <= N:
        raise ValueError("Invalid number of clusters")
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(n_init):
        labels = rng.permutation(N) % n_clusters
        for _ in range(max_iter):
            distances = np.empty((N, n_clusters))
            for c in range(n_clusters):
                members = np.flatnonzero(labels == c)
                distances[:, c] = (np.diag(K) - 2 * K[:, members].mean(axis=1)
                                   + K[np.ix_(members, members)].mean())
            updated = distances.argmin(axis=1)
            # Repair empty clusters by moving a poorly represented point.
            for c in range(n_clusters):
                if not np.any(updated == c):
                    sizes = np.bincount(updated, minlength=n_clusters)
                    candidates = np.flatnonzero(sizes[updated] > 1)
                    j = candidates[np.argmax(distances[candidates, updated[candidates]])]
                    updated[j] = c
            if np.array_equal(labels, updated):
                break
            labels = updated
        objective = sum(np.trace(K[np.ix_(labels == c, labels == c)])
                        - K[np.ix_(labels == c, labels == c)].sum() / np.sum(labels == c)
                        for c in range(n_clusters))
        if best is None or objective < best[0]:
            best = objective, labels.copy()
    return best[1]
