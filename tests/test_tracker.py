import os
import shutil
import unittest
import numpy as np
from pathlib import Path
from src.config_loader import ExperimentConfig
from src.tracker import ExperimentTracker

class TestExperimentTracker(unittest.TestCase):
    def setUp(self):
        self.test_dir = Path("test_results_tmp")
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)

    def tearDown(self):
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)

    def test_tracker_pipeline(self):
        tracker = ExperimentTracker(base_dir=self.test_dir)
        config = ExperimentConfig(dataset_name='circles', layers=3, gamma=1.0, seed=42)
        
        run_dir = tracker.create_run_folder(config)
        self.assertTrue(run_dir.exists())
        
        config_dict = tracker.save_config(config)
        self.assertTrue((run_dir / "config.json").exists())
        
        history = {'loss': [0.5, 0.3], 'rec': [0.4, 0.2], 'dist': [0.1, 0.1]}
        tracker.save_history(history)
        self.assertTrue((run_dir / "history.csv").exists())
        
        metrics = {'ari': 0.85, 'nmi': 0.82, 'silhouette': 0.45}
        tracker.save_metrics_and_summary(config_dict, metrics, exec_time=12.34)
        self.assertTrue((run_dir / "metrics.json").exists())
        self.assertTrue((self.test_dir / "summary_results.csv").exists())
        
        dummy_k = np.eye(10)
        tracker.save_arrays(K_opt=dummy_k)
        self.assertTrue((run_dir / "arrays.npz").exists())
        
        loaded = np.load(run_dir / "arrays.npz")
        self.assertTrue(np.array_equal(loaded['K_opt'], dummy_k))

if __name__ == '__main__':
    unittest.main()
