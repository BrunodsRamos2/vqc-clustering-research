import argparse
import os
import numpy as np
import matplotlib.pyplot as plt
from sklearn import preprocessing
from sklearn.datasets import (
    make_moons, make_circles, make_blobs, fetch_openml,
    load_iris, load_wine, load_breast_cancer, load_digits
)
from sklearn.decomposition import PCA

def make_pinwheel_2d(n_samples: int, arms: int = 3, rad: float = 2.0, rate: float = 0.25, noise: float = 0.05, seed: int = 42):
    np.random.seed(seed)
    n_samples_per_arm = n_samples // arms
    X = []
    y = []
    
    for i in range(arms):
        rads = np.linspace(0.1, rad, n_samples_per_arm)
        noise_vec = np.random.randn(n_samples_per_arm) * noise
        
        theta = (2 * np.pi * i / arms) + rate * rads
        
        x1 = rads * np.cos(theta) + noise_vec
        x2 = rads * np.sin(theta) + noise_vec
        
        arm_data = np.c_[x1, x2]
        X.append(arm_data)
        y.extend([i] * n_samples_per_arm)
        
    X = np.vstack(X)
    y = np.array(y)
    
    indices = np.random.permutation(len(X))
    return X[indices], y[indices]

def make_three_circles(n_samples: int, noise: float = 0.05, seed: int = 42):
    np.random.seed(seed)
    n_per_circle = n_samples // 3
    radii = [0.2, 0.55, 0.9]
    X, y = [], []
    for i, r in enumerate(radii):
        theta = np.linspace(0, 2 * np.pi, n_per_circle, endpoint=False)
        r_noisy = r + np.random.randn(n_per_circle) * noise
        x1 = r_noisy * np.cos(theta)
        x2 = r_noisy * np.sin(theta)
        X.append(np.c_[x1, x2])
        y.extend([i] * n_per_circle)
    X = np.vstack(X)
    y = np.array(y)
    indices = np.random.permutation(len(X))
    return X[indices], y[indices]

def load_data(config):
    np.random.seed(config.seed)
    dataset_name = config.dataset_name.lower()
    
    if dataset_name == 'moons':
        X_raw, y_true = make_moons(n_samples=config.n_samples, noise=config.noise, random_state=config.seed)
    elif dataset_name == 'circles':
        X_raw, y_true = make_circles(n_samples=config.n_samples, noise=config.noise, factor=0.5, random_state=config.seed)
    elif dataset_name == 'three_circles':
        noise_val = getattr(config, 'noise', 0.05)
        X_raw, y_true = make_three_circles(n_samples=config.n_samples, noise=noise_val, seed=config.seed)
    elif dataset_name == 'blobs':
        n_c = getattr(config, 'n_clusters', 3)
        X_raw, y_true = make_blobs(
            n_samples=config.n_samples,
            centers=n_c,
            cluster_std=1.0,
            random_state=config.seed
        )
    elif dataset_name == 'varied':
        n_c = getattr(config, 'n_clusters', 3)
        stds = [1.0, 2.5, 0.5][:n_c] if n_c <= 3 else [1.0] * n_c
        X_raw, y_true = make_blobs(
            n_samples=config.n_samples, 
            centers=n_c, 
            cluster_std=stds, 
            random_state=config.seed
        )
    elif dataset_name == 'pinwheel_2d':
        X_raw, y_true = make_pinwheel_2d(
            n_samples=config.n_samples, 
            arms=config.pinwheel_arms,
            rad=config.pinwheel_rad,
            rate=config.pinwheel_rate,
            noise=config.noise, 
            seed=config.seed
        )
    elif dataset_name == 'iris':
        iris = load_iris()
        X_raw, y_true = iris.data, iris.target
        if config.n_samples < len(X_raw):
            indices = np.random.choice(len(X_raw), config.n_samples, replace=False)
            X_raw, y_true = X_raw[indices], y_true[indices]
    elif dataset_name == 'wine':
        wine = load_wine()
        X_raw, y_true = wine.data, wine.target
        if config.n_samples < len(X_raw):
            indices = np.random.choice(len(X_raw), config.n_samples, replace=False)
            X_raw, y_true = X_raw[indices], y_true[indices]
    elif dataset_name == 'breast_cancer':
        cancer = load_breast_cancer()
        X_raw, y_true = cancer.data, cancer.target
        if config.n_samples < len(X_raw):
            indices = np.random.choice(len(X_raw), config.n_samples, replace=False)
            X_raw, y_true = X_raw[indices], y_true[indices]
    elif dataset_name in ('digits', 'mnist', 'mnist_binary'):
        digits = load_digits()
        n_c = getattr(config, 'n_clusters', 10)
        target_classes = list(range(n_c))
        mask = np.isin(digits.target, target_classes)
        X_filtered, y_filtered = digits.data[mask], digits.target[mask]
        if config.n_samples < len(X_filtered):
            indices = np.random.choice(len(X_filtered), config.n_samples, replace=False)
            X_raw, y_true = X_filtered[indices], y_filtered[indices]
        else:
            X_raw, y_true = X_filtered, y_filtered
    elif dataset_name in ('sonar', 'vehicle', 'glass', 'ecoli', 'ionosphere', 'parkinsons', 'breast-tissue', 'breast_tissue'):
        openml_name = dataset_name.replace('_', '-')
        data_home_dir = os.path.join(os.path.dirname(__file__), '..', 'data_cache')
        data = fetch_openml(name=openml_name, as_frame=False, parser='auto', data_home=data_home_dir)
        X_data = np.nan_to_num(data.data.astype(np.float64), nan=0.0)
        le = preprocessing.LabelEncoder()
        y_data = le.fit_transform(data.target)
        if config.n_samples < len(X_data):
            indices = np.random.choice(len(X_data), config.n_samples, replace=False)
            X_raw, y_true = X_data[indices], y_data[indices]
        else:
            X_raw, y_true = X_data, y_data
    else:
        raise ValueError(f"Dataset '{config.dataset_name}' não suportado!")

    use_pca = getattr(config, 'use_pca', True)
    if use_pca and X_raw.shape[1] > config.n_qubits:
        pca = PCA(n_components=config.n_qubits, random_state=config.seed)
        X_proc = pca.fit_transform(X_raw)
    else:
        X_proc = X_raw
        config.n_qubits = X_proc.shape[1]

    scaler = preprocessing.MinMaxScaler(feature_range=(0, np.pi))
    X_np = scaler.fit_transform(X_proc)
    
    return X_np, y_true, X_raw

def test_dataset(dataset_name: str, n_samples: int = 300, n_qubits: int = 2, use_pca: bool = True, seed: int = 42, n_clusters: int = 3):
    from .config_loader import ExperimentConfig, get_dataset_specs
    from .distances import compute_distance_matrices
    import torch
    import os
    
    ds_specs = get_dataset_specs()
    ds_name_lower = dataset_name.lower()
    if ds_name_lower in ds_specs:
        spec = ds_specs[ds_name_lower]
        n_clusters = spec.get("n_clusters", n_clusters)
        n_qubits = spec.get("n_qubits", n_qubits)
        use_pca = spec.get("use_pca", use_pca)
    elif ds_name_lower in ('moons', 'circles', 'three_circles', 'blobs', 'varied', 'pinwheel_2d', 'iris'):
        use_pca = False
        n_qubits = 4 if ds_name_lower == 'iris' else (3 if ds_name_lower in ('varied', 'pinwheel_2d', 'three_circles', 'blobs') else 2)

    config = ExperimentConfig(
        dataset_name=dataset_name,
        n_samples=n_samples,
        n_clusters=n_clusters,
        n_qubits=n_qubits,
        use_pca=use_pca,
        seed=seed
    )
    
    print(f"\n================ DATASET PRE-TEST: '{dataset_name}' ================")
    X_np, y_true, X_raw = load_data(config)
    
    print(f" Raw Shape: {X_raw.shape}")
    print(f" Scaled Shape (n_qubits={config.n_qubits}, use_pca={use_pca}): {X_np.shape}")
    print(f" Target Classes: {np.unique(y_true)} (Counts: {np.bincount(y_true)})")
    print(f" Data Range: [{X_np.min():.4f}, {X_np.max():.4f}] (Expected [0, pi])")
    
    M_np, D_np, _, _ = compute_distance_matrices(X_np, config, torch.device('cpu'))
    print(f" Geodesic Distance Matrix M shape: {M_np.shape}")
    print(f" Neighborhood Matrix D k-NN connections: {D_np.sum():.0f}")
    
    fig = plt.figure(figsize=(14, 5))
    if X_np.shape[1] == 3:
        ax0 = fig.add_subplot(121, projection='3d')
        ax0.scatter(X_np[:, 0], X_np[:, 1], X_np[:, 2], c=y_true, cmap='Set1', edgecolors='k', alpha=0.85, s=35)
        
        if dataset_name.lower() == 'swiss_roll':
            ax0.view_init(elev=10, azim=-70)
        elif dataset_name.lower() == 's_curve':
            ax0.view_init(elev=10, azim=-80)
        elif dataset_name.lower() == 'pinwheel_3d':
            ax0.view_init(elev=35, azim=-55)
        else:
            ax0.view_init(elev=20, azim=-60)
            
        ax0.set_xlabel("X1")
        ax0.set_ylabel("X2")
        ax0.set_zlabel("X3")
        ax0.set_title(f"Dataset Pre-Test 3D: {dataset_name} ({config.n_qubits} qubits)")
    else:
        ax0 = fig.add_subplot(121)
        ax0.scatter(X_np[:, 0], X_np[:, 1], c=y_true, cmap='Set1', edgecolors='k', alpha=0.8, s=40)
        ax0.set_xlabel("Feature 0 / PCA 1")
        ax0.set_ylabel("Feature 1 / PCA 2")
        ax0.set_title(f"Dataset Pre-Test: {dataset_name} ({config.n_qubits} qubits)")
    
    ax1 = fig.add_subplot(122)
    sort_idx = np.argsort(y_true)
    im = ax1.imshow(M_np[sort_idx][:, sort_idx], cmap='viridis')
    ax1.set_title("Geodesic Matrix M (Sorted)")
    plt.colorbar(im, ax=ax1)
    
    out_dir = os.path.join("results", "data_pretest")
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, f"test_{dataset_name}.png")
    plt.savefig(out_file, bbox_inches='tight', dpi=300)
    plt.close()
    print(f" Saved verification preview plot to: '{out_file}'")
    print(f" STATUS: SUCCESS - Dataset '{dataset_name}' ({config.n_qubits} Qubits, {len(np.unique(y_true))} groups) is ready for training!\n")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Test and verify dataset loading before running VQC experiments.")
    parser.add_argument("--dataset", type=str, default="circles", help="Dataset name")
    parser.add_argument("--samples", type=int, default=300, help="Number of samples")
    parser.add_argument("--qubits", type=int, default=3, help="Number of qubits")
    parser.add_argument("--clusters", type=int, default=3, help="Number of target clusters/groups")
    parser.add_argument("--no_pca", action="store_true", help="Disable PCA")
    args = parser.parse_args()
    
    test_dataset(args.dataset, n_samples=args.samples, n_qubits=args.qubits, use_pca=not args.no_pca, n_clusters=args.clusters)
