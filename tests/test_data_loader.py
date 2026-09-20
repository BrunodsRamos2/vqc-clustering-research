import unittest
import numpy as np
from src.config_loader import ExperimentConfig
from src.data_loader import load_data

class TestDataLoader(unittest.TestCase):
    def test_load_synthetic_datasets(self):
        for name in ['moons', 'circles', 'pinwheel_2d', 'varied']:
            config = ExperimentConfig(dataset_name=name, n_samples=120, seed=42)
            X_np, y_true, X_raw = load_data(config)
            self.assertEqual(len(X_np), len(y_true))
            self.assertGreaterEqual(X_np.min(), 0.0)
            self.assertLessEqual(X_np.max(), np.pi + 1e-5)

    def test_load_real_world_datasets(self):
        for name in ['iris', 'wine', 'breast_cancer', 'digits']:
            config = ExperimentConfig(dataset_name=name, n_samples=50, n_qubits=2, use_pca=True, seed=42)
            X_np, y_true, X_raw = load_data(config)
            self.assertEqual(len(X_np), 50)
            self.assertEqual(X_np.shape[1], 2)
            self.assertGreaterEqual(X_np.min(), 0.0)
            self.assertLessEqual(X_np.max(), np.pi + 1e-5)

if __name__ == '__main__':
    unittest.main()
