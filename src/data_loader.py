import numpy as np
from sklearn import preprocessing
from sklearn.datasets import make_moons, make_circles

def make_pinwheel_2d(n_samples: int, arms: int = 3, rad: float = 2.0, rate: float = 0.25, noise: float = 0.05, seed: int = 42):
    np.random.seed(seed)
    n_samples_per_arm = n_samples // arms
    X = []
    y = []
    
    for i in range(arms):
        # Generate angles and radii
        rads = np.linspace(0, rad, n_samples_per_arm)
        features = np.random.randn(n_samples_per_arm) * noise
        
        theta = (2 * np.pi * i / arms) + rate * rads
        
        x1 = rads * np.cos(theta) + features
        x2 = rads * np.sin(theta) + features
        
        arm_data = np.c_[x1, x2]
        X.append(arm_data)
        y.extend([i] * n_samples_per_arm)
        
    X = np.vstack(X)
    y = np.array(y)
    
    # Shuffle
    indices = np.random.permutation(len(X))
    return X[indices], y[indices]

def make_pinwheel_3d(n_samples: int, arms: int = 3, rad: float = 2.0, rate: float = 0.25, noise: float = 0.05, seed: int = 42):
    # Base 2D pinwheel
    X_2d, y = make_pinwheel_2d(n_samples, arms, rad, rate, noise, seed)
    np.random.seed(seed)
    
    # Add a 3rd dimension: a sine wave over the radius, plus some noise
    radii = np.linalg.norm(X_2d, axis=1)
    x3 = np.sin(radii * 2 * np.pi) + np.random.randn(len(radii)) * noise
    
    X_3d = np.c_[X_2d, x3]
    return X_3d, y

def load_data(config):
    np.random.seed(config.seed)
    
    if config.dataset_name == 'moons':
        X_raw, y_true = make_moons(n_samples=config.n_samples, noise=config.noise, random_state=config.seed)
    elif config.dataset_name == 'circles':
        X_raw, y_true = make_circles(n_samples=config.n_samples, noise=config.noise, factor=0.5, random_state=config.seed)
    elif config.dataset_name == 'pinwheel_2d':
        X_raw, y_true = make_pinwheel_2d(
            n_samples=config.n_samples, 
            arms=config.pinwheel_arms,
            rad=config.pinwheel_rad,
            rate=config.pinwheel_rate,
            noise=config.noise, 
            seed=config.seed
        )
    elif config.dataset_name == 'pinwheel_3d':
        X_raw, y_true = make_pinwheel_3d(
            n_samples=config.n_samples, 
            arms=config.pinwheel_arms,
            rad=config.pinwheel_rad,
            rate=config.pinwheel_rate,
            noise=config.noise, 
            seed=config.seed
        )
    else:
        raise ValueError(f"Dataset '{config.dataset_name}' não suportado!")
        
    scaler = preprocessing.MinMaxScaler(feature_range=(0, np.pi))
    X_np = scaler.fit_transform(X_raw)
    
    return X_np, y_true, X_raw
