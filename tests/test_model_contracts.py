import unittest
import numpy as np
import torch
from sklearn.datasets import make_blobs
from sklearn.metrics import adjusted_rand_score
from sklearn.metrics.pairwise import rbf_kernel
from src.config_loader import ExperimentConfig
from src.model import setup_quantum_model, train_model, generate_kernel_matrix, uqkl_cost
from src.distances import compute_distance_matrices
from src.data_loader import load_data
from src.clustering import kernel_kmeans, geodesic_affinity
from src.umkl_classical import compute_rbf_kernels, solve_kernel_weights, objective_components, train_classical_umkl, select_local_bases


class ModelContracts(unittest.TestCase):
    def setUp(self):
        self.config = ExperimentConfig(dataset_name='moons', n_samples=10, n_qubits=2,
                                       use_pca=False, layers=1, epochs=3, b_neighbors=2,
                                       weight_decay=0, use_early_stopping=False)
        X, _, _ = load_data(self.config)
        self.X = torch.tensor(X, dtype=torch.float32)
        _, _, self.M, self.D = compute_distance_matrices(X, self.config, 'cpu')
        self.qnode = setup_quantum_model(self.config)

    def test_diagnostics_preserve_trajectory_and_match_gradients(self):
        for geometry in ('euclidean', 'geodesic'):
            self.config.distance_metric = geometry
            self.config.weight_decay = .01
            self.config.use_early_stopping = True
            self.config.patience = 2
            self.config.min_delta = 1.0
            _, _, M, D = compute_distance_matrices(self.X.numpy(), self.config, 'cpu')
            plain = train_model(self.config, self.X, M, D, self.qnode, 'cpu')
            rng_plain = torch.get_rng_state().clone()
            observed = train_model(self.config, self.X, M, D, self.qnode, 'cpu', collect_diagnostics=True)
            self.assertTrue(torch.equal(rng_plain, torch.get_rng_state()))
            self.assertTrue(torch.equal(plain[0], observed[0]))
            self.assertTrue(torch.equal(plain[2], observed[2]))
            for key in ('loss', 'rec', 'dist', 'best_epoch', 'stop_reason'):
                self.assertEqual(plain[1][key], observed[1][key])
            rows = observed[1]['diagnostics']
            self.assertEqual(len(rows), len(observed[1]['loss']) + 1)
            w = observed[1]['initial_weights'].clone().requires_grad_()
            loss, rec, dist, _ = uqkl_cost(w, self.X, M, D, 1., self.qnode)
            grad = torch.autograd.grad(loss, w)[0]
            self.assertAlmostEqual(rows[0]['grad_active_norm'], float(grad.norm()), places=5)
            self.assertEqual(rows[0]['weight_displacement'], 0.)
            self.assertAlmostEqual(rows[0]['rec'] + rows[0]['dist_weighted'], float(loss.detach()), places=6)
            self.assertTrue(all(r['grad_cosine'] is None or abs(r['grad_cosine']) <= 1.00001 for r in rows))

    def test_diagnostics_zero_weight_has_undefined_alignment(self):
        self.config.gamma = 0.
        _, h, _ = train_model(self.config, self.X, self.M, self.D, self.qnode, 'cpu', collect_diagnostics=True)
        self.assertTrue(all(r['grad_cosine'] is None and r['grad_dist_weighted_norm'] == 0 for r in h['diagnostics']))
        self.assertTrue(all(np.isfinite(r['dist_unweighted']) for r in h['diagnostics']))

    def test_modes_and_returned_checkpoint(self):
        weights = {}
        for mode in ['untrained', 'rec_only', 'dist_only', 'full']:
            self.config.cost_mode = mode
            w, h, K = train_model(self.config, self.X, self.M, self.D, self.qnode, 'cpu')
            torch.testing.assert_close(K, generate_kernel_matrix(self.X, w, self.qnode))
            self.assertEqual(len(h['loss']), 0 if mode == 'untrained' else 3)
            if mode != 'untrained':
                expected = np.array(h['rec']) if mode == 'rec_only' else np.array(h['dist'])
                if mode == 'full':
                    expected = np.array(h['rec']) + np.array(h['dist'])
                np.testing.assert_allclose(h['loss'], expected, rtol=1e-6)
            weights[mode] = w
        self.assertFalse(torch.equal(weights['untrained'], weights['dist_only']))
        self.assertFalse(torch.equal(weights['rec_only'], weights['dist_only']))

    def test_reconstruction_per_sample(self):
        w = torch.zeros(1, 2, 3)
        _, rec, _, K = uqkl_cost(w, self.X, self.M, self.D, 1, self.qnode)
        local = K * self.D
        local = local / (local.sum(1, keepdim=True) + 1e-8)
        expected = ((self.X - local @ self.X)**2).sum(1).mean()
        torch.testing.assert_close(rec, expected)

    def test_small_improvement_keeps_checkpoint_when_patience_expires(self):
        self.config.cost_mode = 'dist_only'
        self.config.use_early_stopping = True
        self.config.patience = 1
        self.config.min_delta = 10.
        initial_config = ExperimentConfig(**vars(self.config))
        initial_config.cost_mode = 'untrained'
        w0, _, _ = train_model(initial_config, self.X, self.M, self.D, self.qnode, 'cpu')
        w, h, K = train_model(self.config, self.X, self.M, self.D, self.qnode, 'cpu')
        self.assertEqual(h['stop_reason'], 'early_stopping')
        self.assertEqual(h['best_epoch'], 1)
        self.assertFalse(torch.equal(w, w0))
        torch.testing.assert_close(K, generate_kernel_matrix(self.X, w, self.qnode))

    def test_qubits_and_real_scaling(self):
        c = ExperimentConfig(dataset_name='varied', n_samples=12, n_qubits=3, use_pca=False)
        X, _, _ = load_data(c)
        self.assertEqual(X.shape[1], 2)
        self.assertEqual(c.n_qubits, 3)
        c = ExperimentConfig(dataset_name='wine', n_samples=200, n_qubits=4, use_pca=True)
        X, _, raw = load_data(c)
        from sklearn.preprocessing import StandardScaler, MinMaxScaler
        from sklearn.decomposition import PCA
        expected = MinMaxScaler((0, np.pi)).fit_transform(PCA(4, random_state=c.seed).fit_transform(StandardScaler().fit_transform(raw)))
        np.testing.assert_allclose(X, expected)

    def test_classical_controls(self):
        X, y = make_blobs(n_samples=30, centers=[[-4, 0], [4, 0]], cluster_std=.2, random_state=4)
        labels = kernel_kmeans(rbf_kernel(X, gamma=.1), 2, seed=4)
        self.assertEqual(adjusted_rand_score(y, labels), 1.)
        A, sigma = geodesic_affinity(np.zeros((4, 4)))
        self.assertEqual(sigma, 1)
        np.testing.assert_allclose(A, 1)

    def test_qp_against_simplex_grid(self):
        X = self.X.numpy().astype(float)
        kernels = compute_rbf_kernels(X, [0.1, 1])
        D, M = self.D.numpy(), self.M.numpy()
        mu = solve_kernel_weights(X, kernels, D, M, 1, np.array([.5, .5]))
        def loss(w):
            return sum(objective_components(X, np.einsum('m,mij->ij', w, kernels), D, M, 1))
        grid_best = min(loss(np.array([v, 1-v])) for v in np.linspace(0, 1, 1001))
        self.assertLessEqual(loss(mu), grid_best + 1e-5)
        _, K, mu, h = train_classical_umkl(X, b_neighbors=2, epochs=5)
        self.assertTrue(np.all(np.diff(h['loss']) <= 1e-8))
        self.assertTrue(np.all(h['bases'].sum(1) == 2))
        np.testing.assert_allclose(K, np.einsum('m,mij->ij', mu, compute_rbf_kernels(X)))

    def test_greedy_basis_matches_direct_objective_increments(self):
        X = self.X.numpy().astype(float)
        K = compute_rbf_kernels(X, [0.3])[0]
        M = self.M.numpy()
        actual = select_local_bases(X, K, M, 1., 3)
        expected = np.zeros_like(K)
        for i in range(len(X)):
            for _ in range(3):
                candidates = []
                for j in np.flatnonzero(expected[i] == 0):
                    candidate = expected.copy()
                    candidate[i, j] = 1
                    candidates.append((sum(objective_components(X, K, candidate, M, 1.)), j))
                expected[i, min(candidates)[1]] = 1
        np.testing.assert_array_equal(actual, expected)

    def test_kernel_kmeans_linear_kernel_matches_euclidean_objective(self):
        from sklearn.cluster import KMeans
        X, _ = make_blobs(n_samples=50, centers=[[-4, 0], [4, 0]], cluster_std=.5, random_state=8)
        labels = kernel_kmeans(X @ X.T, 2, seed=8)
        inertia = sum(np.sum((X[labels == c] - X[labels == c].mean(0))**2) for c in range(2))
        reference = KMeans(2, n_init=10, random_state=8).fit(X)
        self.assertAlmostEqual(inertia, reference.inertia_, places=8)

    def test_active_loss_gradients_and_zero_epoch_checkpoint(self):
        w = torch.randn(1, 2, 3, dtype=torch.float64, requires_grad=True)
        X, M, D = self.X.double(), self.M.double(), self.D.double()
        for mode in ['full', 'rec_only', 'dist_only']:
            self.assertTrue(torch.autograd.gradcheck(
                lambda parameters: uqkl_cost(parameters, X, M, D, 1., self.qnode, cost_mode=mode)[0],
                (w,), eps=1e-6, atol=1e-5, rtol=1e-3))
        self.config.epochs = 0
        returned, h, K = train_model(self.config, self.X, self.M, self.D, self.qnode, 'cpu')
        self.assertEqual(h['loss'], [])
        self.assertEqual(h['best_epoch'], 0)
        torch.testing.assert_close(K, generate_kernel_matrix(self.X, returned, self.qnode))

    def test_unit_gamma_defaults(self):
        from src.config_loader import get_global_defaults
        self.assertEqual(get_global_defaults()['gammas'], [1.])
        self.assertEqual(ExperimentConfig.for_dataset('wine').gamma, 1.)

    def test_nonmatching_qubits_execute_without_mutation(self):
        for name in ['pinwheel_2d', 'varied']:
            c = ExperimentConfig.for_dataset(name, n_samples=12, layers=1, epochs=1, b_neighbors=2)
            expected_qubits = c.n_qubits
            X, _, _ = load_data(c)
            _, _, M, D = compute_distance_matrices(X, c, 'cpu')
            tensor = torch.tensor(X, dtype=torch.float32)
            w, _, K = train_model(c, tensor, M, D, setup_quantum_model(c), 'cpu')
            self.assertEqual(c.n_qubits, expected_qubits)
            self.assertEqual(w.shape[1], expected_qubits)
            self.assertEqual(tuple(K.shape), (len(X), len(X)))


if __name__ == '__main__':
    unittest.main()
