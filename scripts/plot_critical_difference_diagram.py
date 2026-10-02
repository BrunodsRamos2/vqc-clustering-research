"""
Script para gerar o Diagrama de Diferenca Critica (CD Diagram - Demsar 2006).
Gera o grafico vetorial em PDF e PNG para os 10 datasets reais (N=10, K=7),
onde o teste omnibus de Friedman e Iman-Davenport estabelecem a rejeicao formal de H0
e justificam o teste pos-hoc de Nemenyi (CD = 2.849 a alpha=0.05).
Salva em paper/figures/critical_difference_diagram.pdf e results/statistical_benchmark/plots/nemenyi_cd_diagram.png.
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scikit_posthocs as sp
from scipy.stats import friedmanchisquare, f

def calculate_critical_difference(N, K, alpha=0.05):
    q_table_005 = {2: 1.960, 3: 2.343, 4: 2.569, 5: 2.728, 6: 2.850, 7: 2.949, 8: 3.031, 9: 3.102, 10: 3.164}
    q_alpha = q_table_005.get(K, 2.728)
    cd_val = q_alpha * np.sqrt((K * (K + 1)) / (6.0 * N))
    return cd_val

def generate_cd_diagram():
    base_dir = os.path.dirname(__file__)
    csv_unsupervised = os.path.join(base_dir, '..', 'results', 'statistical_benchmark', 'raw_data', 'runs_metrics_unsupervised.csv')
    csv_raw = os.path.join(base_dir, '..', 'results', 'statistical_benchmark', 'raw_data', 'runs_metrics_raw.csv')

    if os.path.exists(csv_unsupervised):
        print(f"Carregando dados canônicos não-supervisionados de: {csv_unsupervised}")
        df = pd.read_csv(csv_unsupervised)
    else:
        print(f"Aviso: {csv_unsupervised} não encontrado. Filtrando de {csv_raw}...")
        df_raw = pd.read_csv(csv_raw)
        df = df_raw[(df_raw['gamma'] == 10.0) | (df_raw['model'].isin(['kernel_kmeans', 'spectral_rbf', 'dbscan', 'spectral_knn']))]

    synthetic = ['blobs', 'circles', 'moons', 'pinwheel_2d', 'three_circles', 'varied']
    real_datasets = sorted([d for d in df['dataset'].unique() if d not in synthetic])

    display_names = {
        'uqvl_ka_geodesic': 'UQKL-Geo',
        'kernel_kmeans': 'Kernel K-Means',
        'quantum_euclidean': 'UQKL-Euc',
        'spectral_knn': 'Spectral (KNN)',
        'spectral_rbf': 'Spectral (RBF)',
        'ukml_classical': 'Classical UMKL',
        'dbscan': 'DBSCAN'
    }

    df['model_clean'] = df['model'].map(display_names)
    
    # 1. Análise Real-World (N=10) - Foco do Diagrama CD
    df_real = df[df['dataset'].isin(real_datasets)]
    pivot_real = df_real.groupby(['dataset', 'model_clean'])['ari'].mean().unstack()

    ranks_real = pivot_real.rank(axis=1, ascending=False)
    mean_ranks_real = ranks_real.mean(axis=0).sort_values()

    N_real = len(pivot_real)
    K = len(pivot_real.columns)
    alpha = 0.05
    cd_val_real = calculate_critical_difference(N=N_real, K=K, alpha=alpha)

    # Teste de Friedman e Iman-Davenport para N=10
    rank_matrix_real = [pivot_real[col].values for col in pivot_real.columns]
    stat_chi2_real, p_chi2_real = friedmanchisquare(*rank_matrix_real)
    F_F_real = ((N_real - 1) * stat_chi2_real) / (N_real * (K - 1) - stat_chi2_real)
    dof1_real = K - 1
    dof2_real = (K - 1) * (N_real - 1)
    p_FF_real = 1.0 - f.cdf(F_F_real, dof1_real, dof2_real)

    print("=== REAL-WORLD DATASETS (N=10) ===")
    print(f"Friedman Chi2: {stat_chi2_real:.4f}, p = {p_chi2_real:.6e}")
    print(f"Iman-Davenport F_F: {F_F_real:.4f}, p = {p_FF_real:.6e}")
    print(f"Nemenyi CD (alpha=0.05): {cd_val_real:.4f} (esperado: 2.8490)")
    print("Ranks Médios (N=10):")
    print(mean_ranks_real)

    p_nemenyi_real = sp.posthoc_nemenyi_friedman(pivot_real)

    # Gera figura focada nos 10 datasets reais
    fig, ax = plt.subplots(figsize=(10.0, 4.2), dpi=300)
    sp.critical_difference_diagram(mean_ranks_real, p_nemenyi_real, ax=ax)
    ax.set_title(f'Nemenyi Critical Difference (CD) Diagram - Real-World Benchmarks\nCD = {cd_val_real:.4f} (N={N_real} Datasets, K={K} Models, α={alpha})', fontweight='bold', fontsize=12, pad=12)
    plt.tight_layout()

    out_pdf = os.path.join(base_dir, '..', 'paper', 'figures', 'critical_difference_diagram.pdf')
    out_png_paper = os.path.join(base_dir, '..', 'paper', 'figures', 'critical_difference_diagram.png')
    out_png_results = os.path.join(base_dir, '..', 'results', 'statistical_benchmark', 'plots', 'nemenyi_cd_diagram.png')

    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    os.makedirs(os.path.dirname(out_png_results), exist_ok=True)

    fig.savefig(out_pdf, bbox_inches='tight')
    fig.savefig(out_png_paper, dpi=300, bbox_inches='tight')
    fig.savefig(out_png_results, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"\nDiagrama CD (N=10) salvo com sucesso em:\n - {out_pdf}\n - {out_png_paper}\n - {out_png_results}")

if __name__ == '__main__':
    generate_cd_diagram()
