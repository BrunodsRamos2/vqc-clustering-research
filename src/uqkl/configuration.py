import json
import os
from dataclasses import dataclass, fields
from typing import Dict, Any, Optional

DEFAULT_CONFIG_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "config.json")
)

def _read_config_json(config_path: str = DEFAULT_CONFIG_PATH) -> Dict[str, Any]:
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Arquivo de configuração '{config_path}' não encontrado.")
    if os.path.abspath(config_path) == DEFAULT_CONFIG_PATH:
        from pathlib import Path
        root=Path(__file__).resolve().parents[2]/'configs'
        return {'defaults': json.loads((root/'defaults.json').read_text()),
                'dataset_specs': json.loads((root/'datasets.json').read_text())}
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)

def get_global_defaults(config_path: str = DEFAULT_CONFIG_PATH) -> Dict[str, Any]:
    data = _read_config_json(config_path)
    return data.get("defaults", {})

def get_dataset_specs(config_path: str = DEFAULT_CONFIG_PATH) -> Dict[str, Dict[str, Any]]:
    data = _read_config_json(config_path)
    return data.get("dataset_specs", {})

@dataclass
class ExperimentConfig:
    dataset_name: str = 'circles'
    n_samples: int = 200
    noise: float = 0.05
    n_clusters: int = 2
    use_pca: bool = True
    distance_metric: str = 'geodesic'
    n_qubits: int = 2
    layers: int = 10
    b_neighbors: int = 5
    gamma: float = 1.0
    learning_rate: float = 0.05
    weight_decay: float = 0.01
    use_early_stopping: bool = True
    patience: int = 25
    min_delta: float = 0.0001
    min_delta_abs: float = 1e-8
    cost_mode: str = "full"
    standardize_features: bool = True
    epochs: int = 200
    seed: int = 42
    pinwheel_arms: int = 3
    pinwheel_rad: float = 2.0
    pinwheel_rate: float = 0.25


    def __post_init__(self):
        import math
        for name in ('n_samples', 'n_clusters', 'n_qubits', 'layers', 'b_neighbors', 'patience'):
            value = getattr(self, name)
            if not isinstance(value, int) or isinstance(value, bool) or value < 1:
                raise ValueError(f"{name} must be a positive integer")
        if not isinstance(self.epochs, int) or self.epochs < 0:
            raise ValueError("epochs must be a nonnegative integer")
        for name in ('gamma', 'weight_decay', 'min_delta', 'min_delta_abs', 'noise'):
            value = getattr(self, name)
            if not math.isfinite(value) or value < 0:
                raise ValueError(f"{name} must be finite and nonnegative")
        if not math.isfinite(self.learning_rate) or self.learning_rate <= 0:
            raise ValueError("learning_rate must be finite and positive")
        if self.distance_metric not in ('euclidean', 'geodesic'):
            raise ValueError("distance_metric must be euclidean or geodesic")
        if self.cost_mode not in ('full', 'rec_only', 'dist_only', 'untrained'):
            raise ValueError("Unknown cost_mode")

    @classmethod
    def for_dataset(cls, dataset_name: str, config_path: str = DEFAULT_CONFIG_PATH, **overrides) -> "ExperimentConfig":
        return load_config(dataset_name=dataset_name, config_path=config_path, **overrides)

def load_config(dataset_name: Optional[str] = None, config_path: str = DEFAULT_CONFIG_PATH, **overrides) -> ExperimentConfig:
    data = _read_config_json(config_path)
    merged = dict(data.get("defaults", {}))

    if dataset_name is not None:
        name_lower = dataset_name.lower()
        if name_lower not in data.get("dataset_specs", {}):
            raise ValueError(f"Unknown dataset: {dataset_name}")
        specs = data['dataset_specs'][name_lower]
        merged["dataset_name"] = name_lower
        merged.update(specs)

    # Sobrescreve apenas valores que não são None fornecidos via argumento/CLI
    valid_overrides = {k: v for k, v in overrides.items() if v is not None}
    merged.update(valid_overrides)

    # Filtra apenas os campos aceitos pela dataclass ExperimentConfig
    valid_fields = {f.name for f in fields(ExperimentConfig)}
    unknown = set(valid_overrides) - valid_fields
    if unknown:
        raise ValueError(f"Unknown configuration overrides: {sorted(unknown)}")
    filtered_kwargs = {k: v for k, v in merged.items() if k in valid_fields}

    return ExperimentConfig(**filtered_kwargs)
