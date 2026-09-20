import unittest
import numpy as np
from src.ukml_classical import train_classical_ukml, compute_rbf_kernels
from sklearn.datasets import make_blobs, make_moons

class TestClassicalUKML(unittest.TestCase):
    
    def setUp(self):
        np.random.seed(42)
        self.X, self.y = make_moons(n_samples=50, noise=0.05, random_state=42)

    def test_simplex_constraint(self):
        """Verifica se os pesos mu somam 1 e sao não-negativos."""
        _, _, mu_opt, _ = train_classical_ukml(self.X, epochs=20, seed=42)
        self.assertTrue(np.all(mu_opt >= 0.0), "Pesos mu contem valores negativos")
        self.assertAlmostEqual(np.sum(mu_opt), 1.0, places=6, msg="Soma dos pesos mu nao e igual a 1")

    def test_numerical_gradient(self):
        """Verifica a exatidao dos gradientes analiticos comparando com diferencas finitas numéricas."""
        N, D_dim = self.X.shape
        kernels = compute_rbf_kernels(self.X)
        M_num_kernels = len(kernels)
        
        # Matriz M e D
        from sklearn.metrics import pairwise_distances
        from sklearn.neighbors import NearestNeighbors
        M_euc = pairwise_distances(self.X, metric='sqeuclidean')
        nbrs = NearestNeighbors(n_neighbors=6, algorithm='ball_tree').fit(self.X)
        _, indices = nbrs.kneighbors(self.X)
        D = np.zeros((N, N))
        for i in range(N):
            D[i, indices[i, 1:]] = 1.0
            
        gamma_dist = 0.1
        lambda_reg = 0.01
        logits = np.random.randn(M_num_kernels) * 0.1
        
        def compute_loss(z):
            e = np.exp(z - np.max(z))
            mu = e / np.sum(e)
            K_mu = np.sum(mu[:, None, None] * kernels, axis=0)
            K_masked = K_mu * D
            R = self.X - np.dot(K_masked, self.X)
            return 0.5 * np.sum(R**2) + gamma_dist * np.sum(K_mu * M_euc) + 0.5 * lambda_reg * np.sum(mu**2)
            
        def compute_analytical_grad(z):
            e = np.exp(z - np.max(z))
            mu = e / np.sum(e)
            K_mu = np.sum(mu[:, None, None] * kernels, axis=0)
            K_masked = K_mu * D
            R = self.X - np.dot(K_masked, self.X)
            
            dJ_rec_dK = - np.dot(R, self.X.T) * D
            dJ_dist_dK = gamma_dist * M_euc
            dJ_dK = dJ_rec_dK + dJ_dist_dK
            
            grad_mu = np.array([np.sum(dJ_dK * kernels[m]) + lambda_reg * mu[m] for m in range(M_num_kernels)])
            grad_logits = mu * grad_mu - mu * np.sum(mu * grad_mu)
            return grad_logits

        grad_analytical = compute_analytical_grad(logits)
        
        # Gradiente Numérico (Diferenças Finitas Centradas)
        eps = 1e-6
        grad_numerical = np.zeros_like(logits)
        for m in range(M_num_kernels):
            z_plus = logits.copy()
            z_plus[m] += eps
            z_minus = logits.copy()
            z_minus[m] -= eps
            
            loss_plus = compute_loss(z_plus)
            loss_minus = compute_loss(z_minus)
            grad_numerical[m] = (loss_plus - loss_minus) / (2 * eps)

        rel_error = np.linalg.norm(grad_analytical - grad_numerical) / (np.linalg.norm(grad_analytical) + np.linalg.norm(grad_numerical) + 1e-8)
        self.assertLess(rel_error, 1e-4, f"Gradiente analitico difere do numerico! Erro relativo: {rel_error}")

    def test_loss_decreases(self):
        """Verifica se a funcao de custo diminui durante o treinamento."""
        _, _, _, history = train_classical_ukml(self.X, epochs=50, lr=0.01, seed=42)
        losses = history['loss']
        self.assertLess(losses[-1], losses[0], f"Loss nao diminuiu: inicial={losses[0]}, final={losses[-1]}")

if __name__ == '__main__':
    unittest.main()
