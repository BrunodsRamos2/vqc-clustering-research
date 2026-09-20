import os
import sys
import numpy as np
import matplotlib.pyplot as plt

os.environ['MPLCONFIGDIR'] = '/tmp/mpl_cache'
os.makedirs('/tmp/mpl_cache', exist_ok=True)

# Adicionar raiz do projeto ao path para importar módulos de src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import torch
from src.config_loader import ExperimentConfig
from src.data_loader import load_data
from src.distances import compute_distance_matrices
from src.model import setup_quantum_model, train_model

def generate_circles_convergence_plot():
    device = torch.device('cpu')
    seed = 42

    print("Simulando UQKL-Geo no dataset Circles (seed 42, gamma 10.0)...")
    config_geo = ExperimentConfig.for_dataset('circles', n_samples=200, epochs=200, layers=10, patience=25, seed=seed)
    config_geo.distance_metric = 'geodesic'
    config_geo.gamma = 10.0
    X_np, y_true, _ = load_data(config_geo)
    X_tensor = torch.tensor(X_np, device=device, dtype=torch.float32)

    _, _, M_tensor_geo, D_tensor = compute_distance_matrices(X_np, config_geo, device)
    qnode_geo = setup_quantum_model(config_geo)
    _, hist_geo, _ = train_model(config_geo, X_tensor, M_tensor_geo, D_tensor, qnode_geo, device, use_dynamic_gamma=False)

    print("Simulando UQKL-Euc no dataset Circles (seed 42, gamma 10.0)...")
    config_euc = ExperimentConfig.for_dataset('circles', n_samples=200, epochs=200, layers=10, patience=25, seed=seed)
    config_euc.distance_metric = 'euclidean'
    config_euc.gamma = 10.0
    _, _, M_tensor_euc, _ = compute_distance_matrices(X_np, config_euc, device)
    qnode_euc = setup_quantum_model(config_euc)
    _, hist_euc, _ = train_model(config_euc, X_tensor, M_tensor_euc, D_tensor, qnode_euc, device, use_dynamic_gamma=False)

    # Configuração de estilo com 3 painéis lado a lado
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16.0, 4.4), dpi=300)

    epochs_geo = np.arange(1, len(hist_geo['loss']) + 1)
    epochs_euc = np.arange(1, len(hist_euc['loss']) + 1)

    # Painel 1: Perda Total J_total(θ)
    ax1.plot(epochs_geo, hist_geo['loss'], label=r'UQKL-Geo ($\gamma = 10.0$)', color='#1f77b4', linewidth=2.2)
    ax1.plot(epochs_euc, hist_euc['loss'], label=r'UQKL-Euc ($\gamma = 10.0$)', color='#d62728', linewidth=2.0, linestyle='--')
    ax1.set_xlabel('Epoch', fontsize=11, fontweight='bold')
    ax1.set_ylabel(r'Total Cost $J_{\mathrm{total}}(\theta)$', fontsize=11, fontweight='bold')
    ax1.set_title('(a) Overall Cost Convergence', fontsize=12, fontweight='bold')
    ax1.grid(True, linestyle=':', alpha=0.6)
    ax1.legend(loc='upper right', frameon=True, framealpha=0.9)

    # Painel 2: Decomposição UQKL-Geo com dois eixos Y
    color_rec = '#2ca02c'
    ax2.set_xlabel('Epoch', fontsize=11, fontweight='bold')
    ax2.set_ylabel(r'Reconstruction Loss $J_{\mathrm{rec}}(\theta)$', color=color_rec, fontsize=11, fontweight='bold')
    line1 = ax2.plot(epochs_geo, hist_geo['rec'], color=color_rec, linewidth=2.2, label=r'Reconstruction $J_{\mathrm{rec}}$')
    ax2.tick_params(axis='y', labelcolor=color_rec)
    ax2.grid(True, linestyle=':', alpha=0.6)

    ax2_twin = ax2.twinx()
    color_dist = '#ff7f0e'
    ax2_twin.set_ylabel(r'Distortion Penalty $J_{\mathrm{dist}}(\theta)$', color=color_dist, fontsize=11, fontweight='bold')
    line2 = ax2_twin.plot(epochs_geo, hist_geo['dist'], color=color_dist, linewidth=2.2, linestyle='-.', label=r'Distortion $J_{\mathrm{dist}}$')
    ax2_twin.tick_params(axis='y', labelcolor=color_dist)
    ax2_twin.grid(False)

    lines_geo = line1 + line2
    labels_geo = [l.get_label() for l in lines_geo]
    ax2.legend(lines_geo, labels_geo, loc='upper right', frameon=True, framealpha=0.9)
    ax2.set_title('(b) UQKL-Geo Dynamics (Dual Scales)', fontsize=12, fontweight='bold')

    # Painel 3: Decomposição UQKL-Euc com dois eixos Y
    ax3.set_xlabel('Epoch', fontsize=11, fontweight='bold')
    ax3.set_ylabel(r'Reconstruction Loss $J_{\mathrm{rec}}(\theta)$', color=color_rec, fontsize=11, fontweight='bold')
    line3 = ax3.plot(epochs_euc, hist_euc['rec'], color=color_rec, linewidth=2.2, label=r'Reconstruction $J_{\mathrm{rec}}$')
    ax3.tick_params(axis='y', labelcolor=color_rec)
    ax3.grid(True, linestyle=':', alpha=0.6)

    ax3_twin = ax3.twinx()
    color_dist_euc = '#9467bd'
    ax3_twin.set_ylabel(r'Distortion Penalty $J_{\mathrm{dist}}(\theta)$', color=color_dist_euc, fontsize=11, fontweight='bold')
    line4 = ax3_twin.plot(epochs_euc, hist_euc['dist'], color=color_dist_euc, linewidth=2.2, linestyle='--', label=r'Distortion $J_{\mathrm{dist}}$')
    ax3_twin.tick_params(axis='y', labelcolor=color_dist_euc)
    ax3_twin.grid(False)

    lines_euc = line3 + line4
    labels_euc = [l.get_label() for l in lines_euc]
    ax3.legend(lines_euc, labels_euc, loc='upper right', frameon=True, framealpha=0.9)
    ax3.set_title('(c) UQKL-Euc Dynamics (Dual Scales)', fontsize=12, fontweight='bold')

    plt.tight_layout()
    os.makedirs('paper/figures', exist_ok=True)
    out_pdf = 'paper/figures/circles_cost_convergence.pdf'
    out_png = 'paper/figures/circles_cost_convergence.png'
    plt.savefig(out_pdf, format='pdf', bbox_inches='tight')
    plt.savefig(out_png, format='png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Figuras salvas com sucesso em:\n- {out_pdf}\n- {out_png}")

if __name__ == '__main__':
    generate_circles_convergence_plot()

