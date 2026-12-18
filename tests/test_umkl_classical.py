import unittest
import numpy as np
from src.umkl_classical import train_classical_umkl, compute_rbf_kernels
from sklearn.datasets import make_blobs, make_moons

class TestClassicalUMKL(unittest.TestCase):
    
    def setUp(self):
        np.random.seed(42)
        self.X, self.y = make_moons(n_samples=50, noise=0.05, random_state=42)

    def test_simplex_constraint(self):
        """Verifica se os pesos mu somam 1 e sao não-negativos."""
        _, _, mu_opt, _ = train_classical_umkl(self.X, epochs=20, seed=42)
        self.assertTrue(np.all(mu_opt >= 0.0), "Pesos mu contem valores negativos")
        self.assertAlmostEqual(np.sum(mu_opt), 1.0, places=6, msg="Soma dos pesos mu nao e igual a 1")

    def test_distortion_is_local(self):
        from src.umkl_classical import objective_components
        from sklearn.metrics import pairwise_distances
        K = compute_rbf_kernels(self.X)[6]
        bases = np.eye(len(self.X))
        M = pairwise_distances(self.X, metric='sqeuclidean')
        _, distortion = objective_components(self.X, K, bases, M, 1.)
        self.assertEqual(distortion, 0.)
        self.assertGreater(np.sum(K * M), 0.)

    def test_loss_decreases(self):
        """Verifica se a funcao de custo diminui durante o treinamento."""
        _, _, _, history = train_classical_umkl(self.X, epochs=50, seed=42)
        losses = history['loss']
        self.assertLess(losses[-1], losses[0], f"Loss nao diminuiu: inicial={losses[0]}, final={losses[-1]}")

if __name__ == '__main__':
    unittest.main()
