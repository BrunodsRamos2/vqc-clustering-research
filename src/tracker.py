import os
import json
import csv
import dataclasses
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

class ExperimentTracker:
    """
    Lightweight file-based experiment tracker replacing MLflow.
    Saves configs (json), epoch loss history (csv), metrics (json/csv), 
    and raw numpy arrays (npz) in structured directories.
    """
    def __init__(self, base_dir="results"):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)
        self.master_csv = self.base_dir / "summary_results.csv"

    def create_run_folder(self, config, model_name="umkl_vqc"):
        run_name = f"{model_name}_L{config.layers}_g{config.gamma}_seed{config.seed}"
        self.run_dir = self.base_dir / config.dataset_name / run_name
        self.run_dir.mkdir(parents=True, exist_ok=True)
        return self.run_dir

    def save_config(self, config):
        config_dict = dataclasses.asdict(config)
        with open(self.run_dir / "config.json", "w") as f:
            json.dump(config_dict, f, indent=4)
        return config_dict

    def save_history(self, history):
        epochs = len(history['loss'])
        filepath = self.run_dir / "history.csv"
        with open(filepath, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["epoch", "loss", "rec", "dist"])
            for ep in range(epochs):
                writer.writerow([ep + 1, history['loss'][ep], history['rec'][ep], history['dist'][ep]])

    def save_metrics_and_summary(self, config_dict, metrics, exec_time):
        all_metrics = {**metrics, "execution_time_sec": round(exec_time, 4)}
        with open(self.run_dir / "metrics.json", "w") as f:
            json.dump(all_metrics, f, indent=4)

        row = {**config_dict, **all_metrics}
        file_exists = self.master_csv.exists()
        
        # Ensure row values are strings or basic types suitable for CSV
        row_clean = {k: (v if not isinstance(v, (list, tuple, np.ndarray)) else str(v)) for k, v in row.items()}
        
        with open(self.master_csv, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=row_clean.keys())
            if not file_exists:
                writer.writeheader()
            writer.writerow(row_clean)

    def save_plot(self, fig, filename):
        fig.savefig(self.run_dir / filename, bbox_inches='tight', dpi=300)
        plt.close(fig)

    def save_arrays(self, **kwargs):
        np.savez_compressed(self.run_dir / "arrays.npz", **kwargs)
