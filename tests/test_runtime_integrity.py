import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import numpy as np
import pandas as pd

from src.config_loader import ExperimentConfig
from src.distances import compute_distance_matrices
from src.metrics import evaluate_metrics
from src.clustering import kernel_kmeans, geodesic_affinity
from src.statistical_analysis import perform_hypothesis_test, calculate_summary_statistics, calculate_critical_difference, align_labels_to_ground_truth
from src.tracker import ExperimentTracker
from src.validation import validate_collection


class RuntimeIntegrity(unittest.TestCase):
    def test_duplicate_points_exclude_self(self):
        config = ExperimentConfig(b_neighbors=2)
        _, mask, _, _ = compute_distance_matrices(np.zeros((6, 2)), config, 'cpu')
        np.testing.assert_array_equal(mask.diagonal(), 0)
        np.testing.assert_array_equal(mask.sum(1), 2)

    def test_distance_rejects_misspelled_metric_and_invalid_neighbors(self):
        config = ExperimentConfig()
        config.distance_metric = 'geodesci'
        with self.assertRaises(ValueError):
            compute_distance_matrices(np.zeros((6, 2)), config, 'cpu')
        config.distance_metric = 'geodesic'
        with self.assertRaises(ValueError):
            compute_distance_matrices(np.zeros((2, 2)), config, 'cpu')

    def test_disconnected_graph_policy_preserved(self):
        X = np.array([[0., 0.], [1., 0.], [10., 0.], [11., 0.]])
        config = ExperimentConfig(b_neighbors=1)
        M, _, _, _ = compute_distance_matrices(X, config, 'cpu')
        self.assertEqual(M[0, 1], 1.)
        self.assertEqual(M[0, 2], 4.)
        np.testing.assert_array_equal(M, M.T)

    def test_invalid_internal_metrics_are_missing(self):
        metrics = evaluate_metrics(np.zeros((4, 2)), np.zeros(4), np.zeros(4))
        self.assertEqual(metrics['ari'], 1.)
        self.assertTrue(np.isnan(metrics['davies_bouldin']))
        self.assertIn('internal_metrics_reason', metrics)

    def test_small_samples_are_not_identical(self):
        test = perform_hypothesis_test([0., 1.], [1., 0.])
        self.assertEqual(test['test'], 'Insufficient data')
        self.assertTrue(np.isnan(test['pvalue']))
        with self.assertRaises(ValueError):
            perform_hypothesis_test([1, 2, 3], [1])

    def test_statistics_handle_missing_values_and_alpha(self):
        summary = calculate_summary_statistics([np.nan, 1, 2, 3])
        self.assertEqual(summary['mean'], 2.)
        self.assertTrue(np.isnan(calculate_summary_statistics([])['mean']))
        self.assertGreater(calculate_critical_difference(16, 7, .01), calculate_critical_difference(16, 7, .05))
        self.assertAlmostEqual(calculate_critical_difference(16, 7), 2.252, places=2)

    def test_label_colors_handle_noncontiguous_ids(self):
        truth = np.array([10, 10, 20, 20])
        predicted = np.array([5, 5, 3, 3])
        np.testing.assert_array_equal(align_labels_to_ground_truth(truth, predicted), truth)

    def test_kernel_controls_reject_invalid_input_and_repair_empty_clusters(self):
        labels = kernel_kmeans(np.ones((6, 6)), 3)
        self.assertEqual(len(set(labels)), 3)
        with self.assertRaises(ValueError):
            kernel_kmeans(np.eye(3), 2, n_init=0)
        with self.assertRaises(ValueError):
            geodesic_affinity(np.array([[0., -1.], [-1., 0.]]))

    def test_config_rejects_typos_and_matches_protocol(self):
        with self.assertRaises(ValueError):
            ExperimentConfig.for_dataset('moons', gamam=1.)
        config = ExperimentConfig()
        self.assertEqual((config.learning_rate, config.patience, config.epochs), (.05, 25, 200))
        with self.assertRaises(ValueError):
            ExperimentConfig(gamma=float('nan'))

    def test_tracker_preserves_schema_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            tracker = ExperimentTracker(tmp)
            config = ExperimentConfig()
            tracker.create_run_folder(config, 'one')
            tracker.save_metrics_and_summary({'model': 'one'}, {'ari': 1.}, .1)
            tracker.create_run_folder(config, 'two')
            tracker.save_metrics_and_summary({'model': 'two'}, {'ari': .5, 'best_epoch': 2}, .2)
            frame = pd.read_csv(tracker.master_csv)
            self.assertEqual(frame.iloc[1]['best_epoch'], 2)
            self.assertTrue(pd.isna(frame.iloc[0]['best_epoch']))
            with self.assertRaises(FileExistsError):
                tracker.create_run_folder(config, 'two')
            tracker.save_metrics_and_summary({'model': 'two'}, {'ari': np.nan}, .2)
            saved = json.loads((tracker.run_dir / 'metrics.json').read_text())
            self.assertIsNone(saved['ari'])
            with self.assertRaises(ValueError):
                tracker.save_arrays(kernel=None)

    def test_collection_runners_and_saved_contracts(self):
        from backup.run_statistical_benchmark import main as benchmark
        from scripts.run_ablation_study import main as ablation
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            for name, runner, count in [('benchmark', benchmark, 7), ('ablation', ablation, 6)]:
                output = Path(tmp) / name
                runner(['--datasets', 'moons', '--n-runs', '1', '--n-samples', '12', '--epochs', '1', '--layers', '1', '--output-dir', str(output)])
                self.assertEqual(validate_collection(output)['runs'], count)
                manifest_before = (output / 'manifest.json').read_bytes()
                with self.assertRaises(FileExistsError):
                    runner(['--datasets', 'moons', '--n-runs', '1', '--n-samples', '12', '--epochs', '1', '--layers', '1', '--output-dir', str(output)])
                self.assertEqual((output / 'manifest.json').read_bytes(), manifest_before)
                if name == 'ablation':
                    saved = [np.load(path, allow_pickle=False) for path in sorted(output.glob('runs/moons/*/arrays.npz'))]
                    try:
                        for item in saved[1:]:
                            np.testing.assert_array_equal(item['X'], saved[0]['X'])
                            np.testing.assert_array_equal(item['initial_weights'], saved[0]['initial_weights'])
                    finally:
                        for item in saved:
                            item.close()
                csv_path = next((output / 'raw_data').glob('*.csv'))
                frame = pd.read_csv(csv_path)
                frame.iloc[:-1].to_csv(csv_path, index=False)
                with self.assertRaises(ValueError):
                    validate_collection(output)

    def test_invalid_model_is_rejected_before_creating_files(self):
        from backup.run_statistical_benchmark import main
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stderr(io.StringIO()):
            output = Path(tmp) / 'invalid'
            with self.assertRaises(SystemExit):
                main(['--models', 'dbscan', '--output-dir', str(output)])
            self.assertFalse(output.exists())


if __name__ == '__main__':
    unittest.main()
