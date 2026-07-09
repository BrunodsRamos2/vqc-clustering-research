from dataclasses import dataclass

@dataclass
class ExperimentConfig:
    dataset_name: str = 'circles'  # 'moons', 'circles', 'pinwheel_2d', 'pinwheel_3d'
    n_samples: int = 200
    noise: float = 0.05
    n_clusters: int = 2
    
    distance_metric: str = 'geodesic'  # 'geodesic', 'euclidean'
    
    n_qubits: int = 2
    layers: int = 5
    b_neighbors: int = 5
    gamma: float = 1.0
    learning_rate: float = 0.01
    weight_decay: float = 0.01
    epochs: int = 150
    seed: int = 42
    
    use_sparsification: bool = False
    grid_resolution: int = 60
    
    # Pinwheel specific configurations
    pinwheel_arms: int = 3
    pinwheel_rad: float = 2.0
    pinwheel_rate: float = 0.25
