import torch
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import SpectralClustering
from sklearn.svm import SVC
import time

from .config import ExperimentConfig
from .data_loader import load_data
from .distances import compute_distance_matrices
from .model import setup_quantum_model, train_model
from .metrics import evaluate_metrics
from .tracker import ExperimentTracker

def run_experiment(config: ExperimentConfig):
    tracker = ExperimentTracker()
    tracker.save_config(config)
    print(f"=== Starting Experiment: {config.dataset_name} ===")
    print(f"Logging to MLflow...")
    
    device = torch.device("cpu")
    
    # 1. Load Data
    X_np, y_true, X_raw = load_data(config)
    X_tensor = torch.tensor(X_np, device=device, dtype=torch.float32)
    
    # 2. Distance Matrices
    M_np, D_np, M_tensor, D_tensor = compute_distance_matrices(X_np, config, device)
    
    # Plot initial data
    fig_data, axes = plt.subplots(1, 3, figsize=(18, 5))
    if X_np.shape[1] == 2:
        axes[0].scatter(X_np[:, 0], X_np[:, 1], c=y_true, cmap='Set1', edgecolors='white')
    elif X_np.shape[1] == 3:
        axes[0].remove()
        axes[0] = fig_data.add_subplot(131, projection='3d')
        axes[0].scatter(X_np[:, 0], X_np[:, 1], X_np[:, 2], c=y_true, cmap='Set1', edgecolors='white')
    axes[0].set_title(f"Dataset: {config.dataset_name.capitalize()}")
    
    # Sort matrices by true labels for visualization
    sort_idx = np.argsort(y_true)
    M_sorted = M_np[sort_idx][:, sort_idx]
    D_sorted = D_np[sort_idx][:, sort_idx]
    
    im1 = axes[1].imshow(M_sorted, cmap='viridis')
    axes[1].set_title(f"Distance M (Sorted)")
    plt.colorbar(im1, ax=axes[1])
    
    im2 = axes[2].imshow(D_sorted, cmap='binary')
    axes[2].set_title("Neighborhood D (Sorted)")
    plt.colorbar(im2, ax=axes[2])
    tracker.save_plot(fig_data, "01_data_and_matrices.png")
    
    # 3. Setup and Train Quantum Model
    kernel_qnode = setup_quantum_model(config)
    weights, history, K_tensor = train_model(config, X_tensor, M_tensor, D_tensor, kernel_qnode, device)
    K_opt = K_tensor.cpu().numpy()
    
    # Plot training history with two y-axes
    fig_hist, ax1 = plt.subplots(figsize=(10, 5))
    ax1.plot(history['loss'], label='Total Cost', color='black', linewidth=2)
    ax1.plot(history['dist'], label='M Distortion', color='red', linestyle=':')
    ax1.set_xlabel("Epochs")
    ax1.set_ylabel("Cost & M Distortion", color='black')
    ax1.grid(True)
    
    ax2 = ax1.twinx()
    ax2.plot(history['rec'], label='Reconstruction Error', color='blue', linestyle='--')
    ax2.set_ylabel("Reconstruction Error", color='blue')
    
    lines_1, labels_1 = ax1.get_legend_handles_labels()
    lines_2, labels_2 = ax2.get_legend_handles_labels()
    ax1.legend(lines_1 + lines_2, labels_1 + labels_2, loc='upper center', bbox_to_anchor=(0.5, -0.15), ncol=3)
    
    plt.title("UMKL Training History")
    fig_hist.tight_layout()
    tracker.save_plot(fig_hist, "02_training_history.png")
    
    # 4. Spectral Clustering
    if config.use_sparsification:
        K_final = np.zeros_like(K_opt)
        for i in range(len(K_opt)):
            indices = np.argsort(K_opt[i])[-10:]
            K_final[i, indices] = K_opt[i, indices]
        K_final = np.maximum(K_final, K_final.T)
    else:
        K_final = K_opt
        
    sc = SpectralClustering(n_clusters=config.n_clusters, affinity='precomputed', random_state=config.seed)
    labels_pred = sc.fit_predict(K_final)
    
    # 5. Evaluate Metrics
    metrics = evaluate_metrics(X_np, labels_pred)
    tracker.save_metrics(metrics)
    print("Metrics evaluated:", metrics)
    
    # 6. SVM Boundary Visualization (or 3D Plot)
    if X_np.shape[1] == 2:
        svm = SVC(kernel='precomputed')
        svm.fit(K_opt, labels_pred)
        
        x_min, x_max = X_np[:, 0].min() - 0.2, X_np[:, 0].max() + 0.2
        y_min, y_max = X_np[:, 1].min() - 0.2, X_np[:, 1].max() + 0.2
        xx, yy = np.meshgrid(np.linspace(x_min, x_max, config.grid_resolution),
                             np.linspace(y_min, y_max, config.grid_resolution))
        
        grid_pts = np.c_[xx.ravel(), yy.ravel()]
        grid_pts_tensor = torch.tensor(grid_pts, dtype=torch.float32, device=device)
        N_grid = len(grid_pts_tensor)
        
        print(f"Calculating Kernel for grid ({N_grid} points)...")
        actual_n_samples = len(X_np)
        grid_batch = grid_pts_tensor.repeat_interleave(actual_n_samples, dim=0)
        data_batch = X_tensor.repeat(N_grid, 1)
        
        with torch.no_grad():
            probs_grid = kernel_qnode(grid_batch, data_batch, weights)
            
        K_grid = probs_grid[:, 0].reshape(N_grid, actual_n_samples).cpu().numpy()
        Z = svm.predict(K_grid).reshape(xx.shape)
        
        fig_svm, ax = plt.subplots(1, 2, figsize=(16, 6))
        ax[0].scatter(X_np[:, 0], X_np[:, 1], c=labels_pred, cmap='Set1', edgecolors='white', s=50)
        ax[0].set_title(f"Spectral Clustering Output\n(Silhouette: {metrics['silhouette']:.4f})")
        ax[0].set_facecolor('#1a1a24')
        
        levels = np.arange(config.n_clusters + 1) - 0.5
        ax[1].contourf(xx, yy, Z, cmap='Set1', alpha=0.3, levels=levels)
        ax[1].scatter(X_np[:, 0], X_np[:, 1], c=labels_pred, cmap='Set1', edgecolors='white', s=50)
        ax[1].set_title("SVM Decision Boundary\n(Quantum Kernel)")
        ax[1].set_facecolor('#1a1a24')
        
        plt.tight_layout()
        tracker.save_plot(fig_svm, "03_svm_boundary.png")
    elif X_np.shape[1] == 3:
        fig_3d = plt.figure(figsize=(8, 6))
        ax = fig_3d.add_subplot(111, projection='3d')
        ax.scatter(X_np[:, 0], X_np[:, 1], X_np[:, 2], c=labels_pred, cmap='Set1', edgecolors='white', s=50)
        ax.set_title(f"Spectral Clustering Output 3D\n(Silhouette: {metrics['silhouette']:.4f})")
        tracker.save_plot(fig_3d, "03_3d_clusters.png")

    tracker.save_numpy_array(K_opt, "K_opt.npy")
    print("=== Experiment Finished ===")
    return metrics
