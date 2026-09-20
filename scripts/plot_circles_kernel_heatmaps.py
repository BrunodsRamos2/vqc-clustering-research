"""
Script para gerar a Figura 2 do Paper:
'Qualitative Manifold Untangling and Kernel Matrix Block-Diagonalization on Complex Topological Manifolds'.
Painéis:
(a) Ground Truth dos Concentric Circles.
(b) Heatmap da Matriz de Kernel UQKL-Geo (K_theta*), ordenada por cluster verdadeiro.
(c) Heatmap da Matriz de Kernel UQKL-Euc (K_theta*), ordenada por cluster verdadeiro.
Salva em paper/figures/circles_kernel_heatmaps.pdf e .png.
"""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

os.environ['MPLCONFIGDIR'] = '/tmp/mpl_cache'
os.makedirs('/tmp/mpl_cache', exist_ok=True)

def generate_circles_kernel_heatmaps():
    npz_path = os.path.join(os.path.dirname(__file__), '..', 'results', 'statistical_benchmark', 'kernels', 'circles_kernels.npz')
    if not os.path.exists(npz_path):
        raise FileNotFoundError(f"Arquivo não encontrado: {npz_path}")

    data = np.load(npz_path)
    X = data['X_rep']
    y = data['y_true_rep']

    # Ordenar índices por classe verdadeira para evidenciar blocos diagonais
    idx = np.argsort(y)
    K_geo = data['K_uqvl_ka_geodesic_rep'][idx][:, idx]
    K_euc = data['K_quantum_euclidean_rep'][idx][:, idx]

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15.2, 4.4), dpi=300)

    # Painel 1: Scatter Ground Truth 2D
    colors = ['#1f77b4' if label == 0 else '#ff7f0e' for label in y]
    ax1.scatter(X[:, 0], X[:, 1], c=colors, s=28, edgecolors='k', linewidth=0.5, alpha=0.9)
    ax1.set_title('(a) Concentric Circles Manifold', fontsize=12, fontweight='bold')
    ax1.set_xlabel(r'$x_1$', fontsize=11, fontweight='bold')
    ax1.set_ylabel(r'$x_2$', fontsize=11, fontweight='bold')
    ax1.grid(True, linestyle=':', alpha=0.6)
    ax1.set_aspect('equal')

    # Painel 2: Heatmap UQKL-Geo
    im2 = ax2.imshow(K_geo, cmap='viridis', vmin=0.0, vmax=1.0, origin='upper')
    ax2.set_title(r'(b) UQKL-Geo Kernel $K_{\theta^*}$ (Manifold-Adaptive)', fontsize=12, fontweight='bold')
    ax2.set_xlabel('Sample Index (Sorted)', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Sample Index (Sorted)', fontsize=11, fontweight='bold')
    # Linha divisória entre clusters
    split_idx = np.sum(y == 0)
    ax2.axvline(split_idx - 0.5, color='red', linestyle='--', linewidth=1.5, alpha=0.85)
    ax2.axhline(split_idx - 0.5, color='red', linestyle='--', linewidth=1.5, alpha=0.85)

    # Painel 3: Heatmap UQKL-Euc
    im3 = ax3.imshow(K_euc, cmap='viridis', vmin=0.0, vmax=1.0, origin='upper')
    ax3.set_title(r'(c) UQKL-Euc Kernel $K_{\theta^*}$ (Euclidean Stagnation)', fontsize=12, fontweight='bold')
    ax3.set_xlabel('Sample Index (Sorted)', fontsize=11, fontweight='bold')
    ax3.set_ylabel('Sample Index (Sorted)', fontsize=11, fontweight='bold')
    ax3.axvline(split_idx - 0.5, color='red', linestyle='--', linewidth=1.5, alpha=0.85)
    ax3.axhline(split_idx - 0.5, color='red', linestyle='--', linewidth=1.5, alpha=0.85)

    # Barra de cores elegante à direita
    fig.subplots_adjust(right=0.88, wspace=0.28)
    cbar_ax = fig.add_axes([0.90, 0.18, 0.015, 0.68])
    cbar = fig.colorbar(im2, cax=cbar_ax)
    cbar.set_label(r'Quantum Fidelity $K_{ij}(\theta^*) = |\langle \psi(x_i) | \psi(x_j) \rangle|^2$', fontsize=11, fontweight='bold')

    os.makedirs('paper/figures', exist_ok=True)
    out_pdf = 'paper/figures/circles_kernel_heatmaps.pdf'
    out_png = 'paper/figures/circles_kernel_heatmaps.png'
    plt.savefig(out_pdf, format='pdf', bbox_inches='tight')
    plt.savefig(out_png, format='png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Heatmaps salvos com sucesso em:\n- {out_pdf}\n- {out_png}")

if __name__ == '__main__':
    generate_circles_kernel_heatmaps()
