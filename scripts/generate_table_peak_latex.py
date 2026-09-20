"""
Script para exportar a Tabela de Pico (Max ARI) por dataset e modelo em formato LaTeX.
Salva em paper/tables/table_peak_benchmark.tex.
"""

import os
import pandas as pd
import numpy as np

def generate_table_peak_latex():
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'results', 'statistical_benchmark', 'raw_data', 'runs_metrics_raw.csv')
    df = pd.read_csv(csv_path)

    # Selecionar melhor gamma por modelo e dataset com base em ARI médio
    best_configs = df.groupby(['dataset', 'model', 'gamma'])['ari'].mean().reset_index()
    idx_best = best_configs.groupby(['dataset', 'model'])['ari'].idxmax()
    best_gammas = best_configs.loc[idx_best][['dataset', 'model', 'gamma']]

    df_best = pd.merge(df, best_gammas, on=['dataset', 'model', 'gamma'])

    peak_ari = df_best.groupby(['dataset', 'model'])['ari'].max().unstack()

    model_order = [
        ('kernel_kmeans', 'Kernel K-Means'),
        ('spectral_knn', 'Spectral (KNN)'),
        ('spectral_rbf', 'Spectral (RBF)'),
        ('dbscan', 'DBSCAN'),
        ('ukml_classical', 'UMKL (Class.)'),
        ('quantum_euclidean', 'UQKL-Euc'),
        ('uqvl_ka_geodesic', 'UQKL-Geo')
    ]

    synthetic_datasets = ['moons', 'circles', 'three_circles', 'pinwheel_2d', 'blobs', 'varied']
    all_datasets = sorted(df['dataset'].unique(), key=lambda d: (d not in synthetic_datasets, d))

    latex_lines = []
    latex_lines.append(r"\begin{table*}[t!]")
    latex_lines.append(r"\centering")
    latex_lines.append(r"\caption{Peak clustering performance ($\text{Max ARI}$) across the 16 benchmark datasets ($N=30$ independent runs per model). Bold indicates the highest peak score for each dataset.}")
    latex_lines.append(r"\label{tab:peak_benchmark_ari}")
    latex_lines.append(r"\small")
    latex_lines.append(r"\resizebox{\textwidth}{!}{%")
    latex_lines.append(r"\begin{tabular}{l c c c c c c c}")
    latex_lines.append(r"\toprule")
    latex_lines.append(r"\textbf{Dataset} & \textbf{Kernel K-Means} & \textbf{Spectral (KNN)} & \textbf{Spectral (RBF)} & \textbf{DBSCAN} & \textbf{UMKL (Class.)} & \textbf{UQKL-Euc} & \textbf{UQKL-Geo} \\")
    latex_lines.append(r"\midrule")
    latex_lines.append(r"\multicolumn{8}{l}{\textit{\textbf{Synthetic Non-Linear Manifolds}}} \\")

    for d in all_datasets:
        if d == 'breast_cancer':
            latex_lines.append(r"\midrule")
            latex_lines.append(r"\multicolumn{8}{l}{\textit{\textbf{Real-World Benchmark Datasets}}} \\")
        d_display = d.replace('_', ' ').title()
        row_vals = []
        max_val = max([peak_ari.loc[d, m_key] for m_key, _ in model_order])
        for m_key, _ in model_order:
            val = peak_ari.loc[d, m_key]
            if abs(val - max_val) < 1e-4:
                row_vals.append(f"\\textbf{{{val:.3f}}}")
            else:
                row_vals.append(f"{val:.3f}")
        latex_lines.append(f"{d_display} & " + " & ".join(row_vals) + r" \\")

    latex_lines.append(r"\midrule")
    # Médias Sintéticas
    syn_means = [peak_ari.loc[synthetic_datasets, m_key].mean() for m_key, _ in model_order]
    max_syn = max(syn_means)
    syn_row = [f"\\textbf{{{v:.3f}}}" if abs(v - max_syn) < 1e-4 else f"{v:.3f}" for v in syn_means]
    latex_lines.append(r"\textbf{Synthetic Peak Mean} & " + " & ".join(syn_row) + r" \\")

    # Médias Reais
    real_datasets = [d for d in all_datasets if d not in synthetic_datasets]
    real_means = [peak_ari.loc[real_datasets, m_key].mean() for m_key, _ in model_order]
    max_real = max(real_means)
    real_row = [f"\\textbf{{{v:.3f}}}" if abs(v - max_real) < 1e-4 else f"{v:.3f}" for v in real_means]
    latex_lines.append(r"\textbf{Real-World Peak Mean} & " + " & ".join(real_row) + r" \\")

    # Média Geral
    overall_means = [peak_ari[m_key].mean() for m_key, _ in model_order]
    max_all = max(overall_means)
    all_row = [f"\\textbf{{{v:.3f}}}" if abs(v - max_all) < 1e-4 else f"{v:.3f}" for v in overall_means]
    latex_lines.append(r"\textbf{Global Peak Mean} & " + " & ".join(all_row) + r" \\")

    latex_lines.append(r"\bottomrule")
    latex_lines.append(r"\end{tabular}%")
    latex_lines.append(r"}")
    latex_lines.append(r"\end{table*}")

    table_code = "\n".join(latex_lines)
    out_path = os.path.join(os.path.dirname(__file__), '..', 'paper', 'tables', 'table_peak_benchmark.tex')
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(table_code)

    print(f"Tabela de picos gerada com sucesso em: {out_path}")
    return table_code

if __name__ == '__main__':
    generate_table_peak_latex()
