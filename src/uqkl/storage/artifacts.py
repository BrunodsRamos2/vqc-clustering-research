"""Persist one experiment run without silently overwriting earlier runs."""
import csv
import dataclasses
import json
from pathlib import Path

import numpy as np


def json_safe(value):
    if isinstance(value, dict):
        return {key: json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_safe(item) for item in value]
    if isinstance(value, np.ndarray):
        return json_safe(value.tolist())
    if isinstance(value, np.generic):
        return json_safe(value.item())
    if isinstance(value, float) and not np.isfinite(value):
        return None
    return value


def save_json(path, value):
    Path(path).write_text(json.dumps(json_safe(value), indent=2, allow_nan=False) + '\n')


class ExperimentTracker:
    def __init__(self, base_dir='results'):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)
        self.master_csv = self.base_dir / 'summary_results.csv'

    def create_run_folder(self, config, model_name='uqkl'):
        run_name = f'{model_name}_L{config.layers}_g{config.gamma}_seed{config.seed}'
        self.run_dir = self.base_dir / config.dataset_name / run_name
        self.run_dir.mkdir(parents=True, exist_ok=False)
        return self.run_dir

    def save_config(self, config):
        value = dataclasses.asdict(config)
        save_json(self.run_dir / 'config.json', value)
        return value

    def save_history(self, history):
        losses = history.get('loss', [])
        for key in ('rec', 'dist'):
            if len(history.get(key, [])) != len(losses):
                raise ValueError(f'History length mismatch: {key}')
        epochs = history.get('epochs', list(range(1, len(losses) + 1)))
        if len(epochs) != len(losses):
            raise ValueError('History epoch count mismatch')
        with (self.run_dir / 'history.csv').open('w', newline='') as stream:
            writer = csv.writer(stream)
            writer.writerow(['epoch', 'loss', 'rec', 'dist_weighted', 'gamma'])
            initial = history.get('initial_state')
            if initial is not None:
                writer.writerow([0, initial['loss'], initial['rec'], initial['dist'], initial['gamma']])
            gammas = history.get('gamma', [None] * len(losses))
            for index, epoch in enumerate(epochs):
                writer.writerow([epoch, losses[index], history['rec'][index], history['dist'][index], gammas[index]])
        if 'diagnostics' in history:
            rows = history['diagnostics']
            if not rows:
                raise ValueError('Requested diagnostics contain no evaluated states')
            with (self.run_dir / 'diagnostics.csv').open('w', newline='') as stream:
                writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
        metadata = {key: history[key] for key in ('best_epoch', 'best_loss', 'stop_reason') if key in history}
        save_json(self.run_dir / 'checkpoint.json', metadata)

    def save_metrics_and_summary(self, config_dict, metrics, exec_time):
        all_metrics = {**metrics, 'execution_time_sec': float(exec_time)}
        save_json(self.run_dir / 'metrics.json', all_metrics)
        row = json_safe({**config_dict, **all_metrics})
        previous = []
        fields = []
        if self.master_csv.exists():
            with self.master_csv.open(newline='') as stream:
                reader = csv.DictReader(stream)
                fields = reader.fieldnames or []
                previous = list(reader)
        fields += [key for key in row if key not in fields]
        temporary = self.master_csv.with_suffix('.tmp')
        with temporary.open('w', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(previous)
            writer.writerow(row)
        temporary.replace(self.master_csv)

    def save_arrays(self, **kwargs):
        arrays = {key: np.asarray(value) for key, value in kwargs.items()}
        if any(value.dtype.hasobject for value in arrays.values()):
            raise ValueError('Object arrays are not supported; omit missing arrays')
        np.savez_compressed(self.run_dir / 'arrays.npz', **arrays)
