import json
import os
from dataclasses import dataclass, fields
from typing import Dict, Any, Optional

DEFAULT_CONFIG_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "config.json")
)

def _read_config_json(config_path: str = DEFAULT_CONFIG_PATH) -> Dict[str, Any]:
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Arquivo de configuração '{config_path}' não encontrado.")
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
    learning_rate: float = 0.01
    weight_decay: float = 0.01
    use_early_stopping: bool = True
    use_nonlinear_embedding: bool = False
    patience: int = 10
    min_delta: float = 0.0001
    epochs: int = 100
    seed: int = 42
    use_sparsification: bool = False
    grid_resolution: int = 60
    pinwheel_arms: int = 3
    pinwheel_rad: float = 2.0
    pinwheel_rate: float = 0.25

    DATASET_SPECS = get_dataset_specs()

    @classmethod
    def for_dataset(cls, dataset_name: str, config_path: str = DEFAULT_CONFIG_PATH, **overrides) -> "ExperimentConfig":
        return load_config(dataset_name=dataset_name, config_path=config_path, **overrides)

def load_config(dataset_name: Optional[str] = None, config_path: str = DEFAULT_CONFIG_PATH, **overrides) -> ExperimentConfig:
    data = _read_config_json(config_path)
    merged = dict(data.get("defaults", {}))

    if dataset_name is not None:
        name_lower = dataset_name.lower()
        specs = data.get("dataset_specs", {}).get(name_lower, {})
        merged["dataset_name"] = dataset_name
        merged.update(specs)

    # Sobrescreve apenas valores que não são None fornecidos via argumento/CLI
    valid_overrides = {k: v for k, v in overrides.items() if v is not None}
    merged.update(valid_overrides)

    # Filtra apenas os campos aceitos pela dataclass ExperimentConfig
    valid_fields = {f.name for f in fields(ExperimentConfig)}
    filtered_kwargs = {k: v for k, v in merged.items() if k in valid_fields}

    return ExperimentConfig(**filtered_kwargs)
