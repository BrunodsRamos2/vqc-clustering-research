"""Validated extension of an ablation collection, with durable per-run checkpoints."""
import json
from pathlib import Path
import tempfile

import pandas as pd

from src.uqkl.configuration import ExperimentConfig
from src.uqkl.experiments.collection import prepare_collection
from src.uqkl.storage.artifacts import save_json
from src.uqkl.storage.validation import validate_collection

FILENAME = 'ablation_runs_raw.csv'


def checkpoint(output, manifest, rows, status='running', error=None):
    folder = Path(output) / 'raw_data'
    folder.mkdir(exist_ok=True)
    target = folder / FILENAME
    temporary = target.with_suffix('.tmp')
    pd.DataFrame(rows).to_csv(temporary, index=False)
    temporary.replace(target)
    manifest.update(status=status, completed_runs=len(rows))
    if error is not None:
        manifest['error'] = str(error)
    else:
        manifest.pop('error', None)
    save_json(Path(output) / 'manifest.json', manifest)


def resume_collection(args):
    output = Path(args.output_dir)
    manifest = json.loads((output / 'manifest.json').read_text())
    old = manifest['arguments']
    if manifest['suite'] != 'ablation':
        raise ValueError('Resume only supports ablation collections')
    for key in ('seed','n_samples','epochs','layers','gamma','patience','min_delta','min_delta_abs',
                'disable_early_stopping','datasets','scenarios','collect_diagnostics'):
        if old.get(key) != getattr(args,key):
            raise ValueError(f'Resume configuration mismatch: {key}')
    if args.n_runs < old['n_runs']:
        raise ValueError('n-runs is the total target and cannot shrink an existing collection')
    validate_collection(output, allow_incomplete=True)
    data = pd.read_csv(output / 'raw_data' / FILENAME)
    # Detect changed config.json defaults, including fields not exposed in the CLI.
    for row in data.itertuples():
        saved = json.loads((output / 'runs' / row.run_path / 'config.json').read_text())
        current = ExperimentConfig.for_dataset(row.dataset, n_samples=args.n_samples,
            epochs=args.epochs,layers=args.layers,gamma=args.gamma,seed=row.seed,
            patience=args.patience,min_delta=args.min_delta,min_delta_abs=args.min_delta_abs,
            use_early_stopping=not args.disable_early_stopping,
            cost_mode=saved['cost_mode'],distance_metric=saved['distance_metric'])
        from dataclasses import asdict
        if asdict(current) != saved:
            raise ValueError(f'Current resolved configuration differs from saved run: {row.run_path}')
    # Store segment provenance, retaining the original source identity unchanged.
    with tempfile.TemporaryDirectory(prefix='vqc-resume-provenance-') as temp:
        _, segment = prepare_collection(temp, 'ablation', vars(args))
    provenance = output / 'provenance'
    provenance.mkdir(exist_ok=True)
    index = len(list(provenance.glob('before_resume_*.json')))
    save_json(provenance / f'before_resume_{index:03d}.json',manifest)
    save_json(provenance / f'segment_{index:03d}.json',segment)
    manifest.setdefault('resume_segments', []).append({
        'provenance': f'provenance/segment_{index:03d}.json',
        'source_sha256':segment['source_sha256'], 'started_at':segment['started_at'],
        'previous_completed_runs':len(data), 'target_n_runs':args.n_runs})
    manifest['arguments'] = vars(args).copy()
    rows = data.to_dict('records')
    checkpoint(output,manifest,rows)
    return output,manifest,rows
