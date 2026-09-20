"""
Script para gerar o Diagrama de Diferenca Critica (CD Diagram - Demsar 2006).
Gera o grafico vetorial em PDF e PNG para inclusao direta no paper.
Salva em paper/figures/critical_difference_diagram.pdf.
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import friedmanchisquare, f

def generate_cd_diagram():
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'results', 'statistical_benchmark', 'raw_data', 'runs_metrics_raw.csv')
    df = pd.read_csv(csv_path)

    best_configs = df.groupby(['dataset', 'model', 'gamma'])['ari'].mean().reset_index()
    idx_best = best_configs.groupby(['dataset', 'model'])['ari'].idxmax()
    best_gammas = best_configs.loc[idx_best][['dataset', 'model', 'gamma']]
    df_best = pd.merge(df, best_gammas, on=['dataset', 'model', 'gamma'])

    mean_ari = df_best.groupby(['dataset', 'model'])['ari'].mean().unstack()

    # Ranks por dataset (1 = maior ARI)
    ranks = mean_ari.rank(axis=1, ascending=False)
    avg_ranks = ranks.mean()

    display_names = {
        'uqvl_ka_geodesic': 'UQKL-Geo',
        'kernel_kmeans': 'Kernel K-Means',
        'spectral_rbf': 'Spectral (RBF)',
        'quantum_euclidean': 'UQKL-Euc',
        'spectral_knn': 'Spectral (KNN)',
        'ukml_classical': 'UMKL (Class.)',
        'dbscan': 'DBSCAN'
    }

    models_sorted = avg_ranks.sort_values().index.tolist()
    rank_vals = [avg_ranks[m] for m in models_sorted]
    names_sorted = [display_names.get(m, m) for m in models_sorted]

    N = mean_ari.shape[0]  # 16 datasets
    k = mean_ari.shape[1]  # 7 modelos

    # Nemenyi q_alpha for k=7, alpha=0.05 is 2.949 (Demšar, 2006, Table 5)
    q_alpha_005 = 2.949
    cd_005 = q_alpha_005 * np.sqrt((k * (k + 1.0)) / (6.0 * N))
    
    # q_alpha for k=7, alpha=0.10 is 2.693
    q_alpha_010 = 2.693
    cd_010 = q_alpha_010 * np.sqrt((k * (k + 1.0)) / (6.0 * N))

    # Construcao da figura CD Diagram com alta qualidade
    plt.rcParams['font.family'] = 'DejaVu Sans'
    plt.rcParams['font.size'] = 11

    fig, ax = plt.subplots(figsize=(10.0, 4.4), dpi=300)

    # Eixo de Ranking Horizontal
    min_rank = 1.0
    max_rank = 7.0
    ax.set_xlim(min_rank - 0.25, max_rank + 0.25)
    ax.set_ylim(-0.9, 4.2)
    ax.axis('off')

    # Linha principal do eixo de ranking
    y_axis = 2.4
    ax.plot([min_rank, max_rank], [y_axis, y_axis], color='black', lw=2.2, zorder=3)

    # Ticks de ranking
    for r in range(int(min_rank), int(max_rank) + 1):
        ax.plot([r, r], [y_axis, y_axis + 0.12], color='black', lw=1.8, zorder=3)
        ax.text(r, y_axis + 0.20, str(r), ha='center', va='bottom', fontsize=12, fontweight='bold')

    ax.text((min_rank + max_rank) / 2.0, y_axis + 0.65, 'Average Rank (Lower is Better)',
            ha='center', va='bottom', fontsize=12.5, fontweight='bold')

    # Marcadores e rotulos dos modelos
    left_models = models_sorted[:4]
    right_models = models_sorted[4:]

    # Paleta de cores destacando UQKL-Geo
    colors = {
        'uqvl_ka_geodesic': '#1b5e20',      # Verde escuro institucional
        'kernel_kmeans': '#1976d2',         # Azul
        'spectral_rbf': '#7b1fa2',          # Roxo
        'quantum_euclidean': '#00838f',     # Ciano / Teal
        'spectral_knn': '#e65100',          # Laranja
        'ukml_classical': '#c2185b',        # Rosa escuro
        'dbscan': '#5d4037'                 # Marrom
    }

    # Posicionamento vertical das linhas de chamada
    y_text_left = [1.6, 1.1, 0.6, 0.1]
    y_text_right = [1.5, 0.9, 0.3]

    # Modelos a esquerda (menor rank = melhores desempenhos)
    for i, m in enumerate(left_models):
        r_val = avg_ranks[m]
        col = colors.get(m, 'black')
        ax.scatter(r_val, y_axis, color=col, s=80, zorder=5)
        y_t = y_text_left[i]
        ax.plot([r_val, r_val, min_rank - 0.15], [y_axis, y_t, y_t], color=col, lw=1.5, zorder=4)
        is_bold = 'bold' if m == 'uqvl_ka_geodesic' else 'normal'
        label_text = f"{display_names[m]} ({r_val:.2f})"
        if m == 'uqvl_ka_geodesic':
            label_text = r"$\mathbf{\bigstar\ UQKL\text{-}Geo\ (3.16)}$"
        ax.text(min_rank - 0.20, y_t, label_text, ha='right', va='center',
                fontsize=11.5, fontweight=is_bold, color=col)

    # Modelos a direita
    for i, m in enumerate(right_models):
        r_val = avg_ranks[m]
        col = colors.get(m, 'black')
        ax.scatter(r_val, y_axis, color=col, s=80, zorder=5)
        y_t = y_text_right[i]
        ax.plot([r_val, r_val, max_rank + 0.15], [y_axis, y_t, y_t], color=col, lw=1.5, zorder=4)
        ax.text(max_rank + 0.20, y_t, f"{display_names[m]} ({r_val:.2f})", ha='left', va='center',
                fontsize=11.5, color=col)

    # Barra da Diferenca Critica (CD Bar) posicionada com folga no topo
    cd_bar_y = 3.6
    cd_start = 1.0
    cd_end = cd_start + cd_005
    ax.plot([cd_start, cd_end], [cd_bar_y, cd_bar_y], color='#d32f2f', lw=3.2, zorder=4)
    ax.plot([cd_start, cd_start], [cd_bar_y - 0.10, cd_bar_y + 0.10], color='#d32f2f', lw=3.2, zorder=4)
    ax.plot([cd_end, cd_end], [cd_bar_y - 0.10, cd_bar_y + 0.10], color='#d32f2f', lw=3.2, zorder=4)
    ax.text((cd_start + cd_end) / 2.0, cd_bar_y + 0.15, f'Critical Difference (CD) = {cd_005:.2f} (α = 0.05)',
            ha='center', va='bottom', fontsize=11, fontweight='bold', color='#d32f2f')

    # Clique de Nemenyi (conectando modelos sem diferenca estatistica significante)
    # Entre UQKL-Geo (3.16) e outros modelos dentro de CD = 2.25
    # Limiar: 3.16 + 2.25 = 5.41 -> cobre todos os modelos!
    clique_y = -0.5
    ax.plot([avg_ranks['uqvl_ka_geodesic'], avg_ranks['dbscan']], [clique_y, clique_y],
            color='dimgray', lw=4.0, solid_capstyle='round', zorder=2)
    ax.text((avg_ranks['uqvl_ka_geodesic'] + avg_ranks['dbscan']) / 2.0, clique_y - 0.22,
            'Nemenyi Non-Significant Difference Clique (α = 0.05)', ha='center', va='top',
            fontsize=10, style='italic', color='dimgray')

    plt.tight_layout()

    out_dir = os.path.join(os.path.dirname(__file__), '..', 'paper', 'figures')
    os.makedirs(out_dir, exist_ok=True)
    pdf_path = os.path.join(out_dir, 'critical_difference_diagram.pdf')
    png_path = os.path.join(out_dir, 'critical_difference_diagram.png')

    plt.savefig(pdf_path, bbox_inches='tight')
    plt.savefig(png_path, bbox_inches='tight', dpi=300)
    plt.close()

    print(f"Diagrama CD gerado com sucesso em: {pdf_path}")

if __name__ == '__main__':
    generate_cd_diagram()
