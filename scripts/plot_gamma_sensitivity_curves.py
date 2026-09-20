"""
Script para gerar a Figura 4 do Paper:
'Empirical Sensitivity of Unsupervised Clustering to Distortion Multiplier gamma'.
Gera painéis comparativos:
(a) Synthetic Manifolds: ARI médio vs gamma (log-scale) comparando UQKL-Geo, UQKL-Euc e UMKL.
(b) Real-World Benchmarks: ARI médio vs gamma comparando os modelos.
(c) Overall Benchmark: Média ponderada global vs gamma.
Salva em paper/figures/gamma_sensitivity_curves.pdf e .png.
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def generate_gamma_sensitivity_plot():
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'results', 'statistical_benchmark', 'raw_data', 'runs_metrics_raw.csv')
    df = pd.read_csv(csv_path)

    synthetic = ['moons', 'circles', 'three_circles', 'pinwheel_2d', 'blobs', 'varied']
    gammas = [0.01, 0.1, 1.0, 10.0]

    models_info = [
        ('uqvl_ka_geodesic', 'UQKL-Geo', '#1b5e20', 'o', '-'),
        ('quantum_euclidean', 'UQKL-Euc', '#00838f', 's', '--'),
        ('ukml_classical', 'UMKL (Class.)', '#c2185b', '^', '-.')
    ]

    plt.rcParams['font.family'] = 'DejaVu Sans'
    plt.rcParams['font.size'] = 11

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15.2, 4.4), dpi=300)

    # Painel (a): Synthetic Manifolds
    for m_key, m_label, col, mark, lstyle in models_info:
        sub = df[df['model'] == m_key]
        piv = sub.groupby(['dataset', 'gamma'])['ari'].mean().unstack()
        means = piv.loc[synthetic].mean().loc[gammas].values
        stds = piv.loc[synthetic].std().loc[gammas].values
        ax1.plot(gammas, means, label=m_label, color=col, marker=mark, lw=2.2, markersize=7, linestyle=lstyle)
        ax1.fill_between(gammas, means - 0.25 * stds, means + 0.25 * stds, color=col, alpha=0.15)

    ax1.set_xscale('log')
    ax1.set_title('(a) Synthetic Manifolds (6 Datasets)', fontsize=12, fontweight='bold')
    ax1.set_xlabel(r'Distortion Trade-off $\gamma$', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Mean Adjusted Rand Index (ARI)', fontsize=11, fontweight='bold')
    ax1.set_ylim(-0.05, 1.02)
    ax1.grid(True, linestyle=':', alpha=0.6)
    ax1.legend(loc='lower right', framealpha=0.9)

    # Painel (b): Real-World Benchmarks
    for m_key, m_label, col, mark, lstyle in models_info:
        sub = df[df['model'] == m_key]
        piv = sub.groupby(['dataset', 'gamma'])['ari'].mean().unstack()
        real_idx = [d for d in piv.index if d not in synthetic]
        means = piv.loc[real_idx].mean().loc[gammas].values
        stds = piv.loc[real_idx].std().loc[gammas].values
        ax2.plot(gammas, means, label=m_label, color=col, marker=mark, lw=2.2, markersize=7, linestyle=lstyle)
        ax2.fill_between(gammas, means - 0.25 * stds, means + 0.25 * stds, color=col, alpha=0.15)

    ax2.set_xscale('log')
    ax2.set_title('(b) Real-World Benchmarks (10 Datasets)', fontsize=12, fontweight='bold')
    ax2.set_xlabel(r'Distortion Trade-off $\gamma$', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Mean Adjusted Rand Index (ARI)', fontsize=11, fontweight='bold')
    ax2.set_ylim(0.18, 0.42)
    ax2.grid(True, linestyle=':', alpha=0.6)
    ax2.legend(loc='lower right', framealpha=0.9)

    # Painel (c): Overall Benchmark
    for m_key, m_label, col, mark, lstyle in models_info:
        sub = df[df['model'] == m_key]
        piv = sub.groupby(['dataset', 'gamma'])['ari'].mean().unstack()
        means = piv.mean().loc[gammas].values
        stds = piv.std().loc[gammas].values
        ax3.plot(gammas, means, label=m_label, color=col, marker=mark, lw=2.2, markersize=7, linestyle=lstyle)
        ax3.fill_between(gammas, means - 0.25 * stds, means + 0.25 * stds, color=col, alpha=0.15)

    ax3.set_xscale('log')
    ax3.set_title('(c) Overall Benchmark (16 Datasets)', fontsize=12, fontweight='bold')
    ax3.set_xlabel(r'Distortion Trade-off $\gamma$', fontsize=11, fontweight='bold')
    ax3.set_ylabel('Mean Adjusted Rand Index (ARI)', fontsize=11, fontweight='bold')
    ax3.set_ylim(0.25, 0.58)
    ax3.grid(True, linestyle=':', alpha=0.6)
    ax3.legend(loc='lower right', framealpha=0.9)

    plt.tight_layout()

    out_dir = os.path.join(os.path.dirname(__file__), '..', 'paper', 'figures')
    os.makedirs(out_dir, exist_ok=True)
    pdf_path = os.path.join(out_dir, 'gamma_sensitivity_curves.pdf')
    png_path = os.path.join(out_dir, 'gamma_sensitivity_curves.png')

    plt.savefig(pdf_path, bbox_inches='tight')
    plt.savefig(png_path, bbox_inches='tight', dpi=300)
    plt.close()

    print(f"Curvas de sensibilidade de gamma geradas com sucesso em: {pdf_path}")

if __name__ == '__main__':
    generate_gamma_sensitivity_plot()

