import os
import numpy as np
from sklearn import preprocessing
from sklearn.datasets import (
    make_moons, make_circles, make_blobs, fetch_openml,
    load_iris, load_wine, load_breast_cancer, load_digits
)
from sklearn.decomposition import PCA

def make_pinwheel_2d(n_samples: int, arms: int = 3, rad: float = 2.0, rate: float = 0.25, noise: float = 0.05, seed: int = 42):
    rng = np.random.RandomState(seed)
    n_samples_per_arm = n_samples // arms
    X = []
    y = []
    
    for i in range(arms):
        rads = np.linspace(0.1, rad, n_samples_per_arm)
        noise_vec = rng.randn(n_samples_per_arm) * noise
        
        theta = (2 * np.pi * i / arms) + rate * rads
        
        x1 = rads * np.cos(theta) + noise_vec
        x2 = rads * np.sin(theta) + noise_vec
        
        arm_data = np.c_[x1, x2]
        X.append(arm_data)
        y.extend([i] * n_samples_per_arm)
        
    X = np.vstack(X)
    y = np.array(y)
    
    indices = rng.permutation(len(X))
    return X[indices], y[indices]

def make_three_circles(n_samples: int, noise: float = 0.05, seed: int = 42):
    rng = np.random.RandomState(seed)
    n_per_circle = n_samples // 3
    radii = [0.2, 0.55, 0.9]
    X, y = [], []
    for i, r in enumerate(radii):
        theta = np.linspace(0, 2 * np.pi, n_per_circle, endpoint=False)
        r_noisy = r + rng.randn(n_per_circle) * noise
        x1 = r_noisy * np.cos(theta)
        x2 = r_noisy * np.sin(theta)
        X.append(np.c_[x1, x2])
        y.extend([i] * n_per_circle)
    X = np.vstack(X)
    y = np.array(y)
    indices = rng.permutation(len(X))
    return X[indices], y[indices]

def load_data(config):
    rng = np.random.RandomState(config.seed)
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
            indices = rng.choice(len(X_raw), config.n_samples, replace=False)
            X_raw, y_true = X_raw[indices], y_true[indices]
    elif dataset_name == 'wine':
        wine = load_wine()
        X_raw, y_true = wine.data, wine.target
        if config.n_samples < len(X_raw):
            indices = rng.choice(len(X_raw), config.n_samples, replace=False)
            X_raw, y_true = X_raw[indices], y_true[indices]
    elif dataset_name == 'breast_cancer':
        cancer = load_breast_cancer()
        X_raw, y_true = cancer.data, cancer.target
        if config.n_samples < len(X_raw):
            indices = rng.choice(len(X_raw), config.n_samples, replace=False)
            X_raw, y_true = X_raw[indices], y_true[indices]
    elif dataset_name == 'digits':
        digits = load_digits()
        n_c = getattr(config, 'n_clusters', 10)
        target_classes = list(range(n_c))
        mask = np.isin(digits.target, target_classes)
        X_filtered, y_filtered = digits.data[mask], digits.target[mask]
        if config.n_samples < len(X_filtered):
            indices = rng.choice(len(X_filtered), config.n_samples, replace=False)
            X_raw, y_true = X_filtered[indices], y_filtered[indices]
        else:
            X_raw, y_true = X_filtered, y_filtered
    elif dataset_name in ('sonar', 'vehicle', 'glass', 'ecoli', 'ionosphere', 'parkinsons'):
        openml_name = dataset_name.replace('_', '-')
        data_home_dir = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'data_cache')
        data = fetch_openml(name=openml_name, as_frame=False, parser='auto', data_home=data_home_dir)
        X_data = np.nan_to_num(data.data.astype(np.float64), nan=0.0)
        le = preprocessing.LabelEncoder()
        y_data = le.fit_transform(data.target)
        if config.n_samples < len(X_data):
            indices = rng.choice(len(X_data), config.n_samples, replace=False)
            X_raw, y_true = X_data[indices], y_data[indices]
        else:
            X_raw, y_true = X_data, y_data
    else:
        raise ValueError(f"Dataset '{config.dataset_name}' não suportado!")

    # Keep raw data for complementary evaluations; scale real attributes before PCA.
    synthetic = {'moons', 'circles', 'three_circles', 'blobs', 'varied', 'pinwheel_2d'}
    X_input = X_raw
    if dataset_name not in synthetic and getattr(config, 'standardize_features', True):
        X_input = preprocessing.StandardScaler().fit_transform(X_raw)

    use_pca = getattr(config, 'use_pca', True)
    if use_pca and X_input.shape[1] > config.n_qubits:
        pca = PCA(n_components=config.n_qubits, random_state=config.seed)
        X_proc = pca.fit_transform(X_input)
    else:
        X_proc = X_input

    scaler = preprocessing.MinMaxScaler(feature_range=(0, np.pi))
    X_np = scaler.fit_transform(X_proc)
    
    return X_np, y_true, X_raw
