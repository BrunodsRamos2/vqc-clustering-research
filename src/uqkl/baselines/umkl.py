"""UMKL of Zhuang, Wang, Hoi and Lan (ACML 2011), Eq. 6.

Rows represent the local bases of each sample (transpose of the paper's
column convention). Reconstruction is unnormalized and distortion local.
"""
import numpy as np
from scipy.optimize import minimize
from sklearn.cluster import SpectralClustering
from sklearn.metrics import pairwise_distances
from sklearn.neighbors import NearestNeighbors


def compute_rbf_kernels(X, gammas=None):
    gammas = [2.0**p for p in range(-6, 7)] if gammas is None else gammas
    return np.exp(-np.asarray(gammas)[:, None, None] * pairwise_distances(X, metric="sqeuclidean"))


def objective_components(X, K, bases, distances, gamma):
    residual = X - (K * bases) @ X
    return 0.5 * np.sum(residual**2), gamma * np.sum(K * bases * distances)


def solve_kernel_weights(X, kernels, bases, distances, gamma, initial, tolerance=1e-9):
    reconstructions = (kernels * bases[None]) @ X
    Q = np.einsum('mid,nid->mn', reconstructions, reconstructions)
    linear = (-np.einsum('mid,id->m', reconstructions, X)
              + gamma * np.sum(kernels * bases[None] * distances[None], axis=(1, 2)))
    # Scaling both the objective and gradient preserves its minimizer.
    scale = max(1.0, np.max(np.abs(Q)), np.max(np.abs(linear)))
    result = minimize(lambda mu: (0.5 * mu @ Q @ mu + linear @ mu) / scale,
                      initial, jac=lambda mu: (Q @ mu + linear) / scale,
                      method="SLSQP", bounds=[(0., 1.)] * len(initial),
                      constraints=[{"type": "eq", "fun": lambda mu: mu.sum() - 1.,
                                    "jac": lambda mu: np.ones_like(mu)}],
                      options={"ftol": tolerance, "maxiter": 1000})
    if not result.success:
        raise RuntimeError(f"UMKL simplex QP failed: {result.message}")
    mu = np.maximum(result.x, 0.)
    return mu / mu.sum()


def select_local_bases(X, K, distances, gamma, count):
    """Greedy cardinality-constrained basis update, including all candidates.

    Like Eq. 6, no exclusion of self is imposed. This is independent of the
    fixed neighbor graph used by UQKL.
    """
    gram = X @ X.T
    bases = np.zeros_like(K)
    for i in range(len(X)):
        coefficients = K[i]
        Q = coefficients[:, None] * coefficients[None, :] * gram
        linear = 2 * coefficients * (gamma * distances[i] - gram[i])
        available = np.ones(len(X), dtype=bool)
        increments = np.diag(Q) + linear
        for _ in range(count):
            j = np.argmin(np.where(available, increments, np.inf))
            bases[i, j] = 1.
            available[j] = False
            increments += 2 * Q[j]
    return bases


def train_classical_umkl(X, n_clusters=2, b_neighbors=5, gamma_dist=1.0,
                         epochs=200, seed=42, tolerance=1e-8):
    X = np.asarray(X, dtype=float)
    if X.ndim != 2 or X.shape[1] < 1 or not np.isfinite(X).all():
        raise ValueError("Expected finite two-dimensional data")
    if not 1 <= b_neighbors < len(X) or epochs < 1:
        raise ValueError("Require 1 <= b_neighbors < N and positive epochs")
    if not 1 <= n_clusters < len(X) or not np.isfinite(gamma_dist) or gamma_dist < 0:
        raise ValueError("Invalid cluster count or distortion weight")
    distances = pairwise_distances(X, metric="sqeuclidean")
    kernels = compute_rbf_kernels(X)
    mu = np.full(len(kernels), 1. / len(kernels))
    neighbors = NearestNeighbors(n_neighbors=b_neighbors + 1).fit(X).kneighbors(X, return_distance=False)
    bases = np.zeros((len(X), len(X)))
    for i, row in enumerate(neighbors):
        bases[i, row[row != i][:b_neighbors]] = 1.
    history = {"loss": [], "rec": [], "dist": [], "epochs": []}
    K = np.einsum('m,mij->ij', mu, kernels)
    rec, dist = objective_components(X, K, bases, distances, gamma_dist)
    history['loss'].append(rec + dist)
    history['rec'].append(rec); history['dist'].append(dist); history['epochs'].append(0)
    stop_reason = "max_epochs"
    for epoch in range(epochs):
        old = rec + dist
        candidate_mu = solve_kernel_weights(X, kernels, bases, distances, gamma_dist, mu)
        candidate_K = np.einsum('m,mij->ij', candidate_mu, kernels)
        r, d = objective_components(X, candidate_K, bases, distances, gamma_dist)
        if r + d <= old:
            mu, K, rec, dist = candidate_mu, candidate_K, r, d
        candidate = select_local_bases(X, K, distances, gamma_dist, b_neighbors)
        r, d = objective_components(X, K, candidate, distances, gamma_dist)
        # Greedy selection is approximate: retain the current bases if worse.
        if r + d <= rec + dist:
            bases, rec, dist = candidate, r, d
        history['loss'].append(rec + dist)
        history['rec'].append(rec); history['dist'].append(dist); history['epochs'].append(epoch + 1)
        if old - rec - dist <= tolerance * max(1., abs(old)):
            stop_reason = "tolerance"
            break
    history.update(gamma=[gamma_dist] * len(history["loss"]),
                   best_epoch=history["epochs"][-1], best_loss=rec + dist,
                   stop_reason=stop_reason)
    history['bases'] = bases
    labels = SpectralClustering(n_clusters=n_clusters, affinity="precomputed", random_state=seed).fit_predict(K)
    return labels, K, mu, history
