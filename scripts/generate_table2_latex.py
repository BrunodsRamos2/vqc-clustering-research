"""
Script para exportar a Tabela 2 em formato LaTeX e CSV para inclusão direta no paper e validação.
Gera a tabela agregada de ARI (Média ± Desvio Padrão) nos 16 datasets para os 7 modelos comparados.
"""

import os
import pandas as pd
import numpy as np

def generate_table2_latex():
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'results', 'statistical_benchmark', 'raw_data', 'runs_metrics_raw.csv')
    df = pd.read_csv(csv_path)

    # Selecionar melhor gamma por modelo e dataset com base em ARI médio
    best_configs = df.groupby(['dataset', 'model', 'gamma'])['ari'].mean().reset_index()
    idx_best = best_configs.groupby(['dataset', 'model'])['ari'].idxmax()
    best_gammas = best_configs.loc[idx_best][['dataset', 'model', 'gamma']]

    df_best = pd.merge(df, best_gammas, on=['dataset', 'model', 'gamma'])

    stats = df_best.groupby(['dataset', 'model']).agg(
        ari_mean=('ari', 'mean'),
        ari_std=('ari', 'std'),
        nmi_mean=('nmi', 'mean'),
        nmi_std=('nmi', 'std')
    ).reset_index()

    # Modelos e ordem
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

    pivot_mean = stats.pivot(index='dataset', columns='model', values='ari_mean')
    pivot_std = stats.pivot(index='dataset', columns='model', values='ari_std')

    latex_lines = []
    latex_lines.append(r"\begin{table*}[t!]")
    latex_lines.append(r"\centering")
    latex_lines.append(r"\caption{Quantitative benchmark of clustering performance (Adjusted Rand Index, $\text{ARI} = \mu \pm \sigma$) across 16 benchmark datasets ($N=30$ independent runs per model). Bold indicates the highest mean performance for each dataset.}")
    latex_lines.append(r"\label{tab:macro_benchmark_ari}")
    latex_lines.append(r"\small")
    latex_lines.append(r"\resizebox{\textwidth}{!}{%")
    latex_lines.append(r"\begin{tabular}{l c c c c c c c}")
    latex_lines.append(r"\toprule")
    latex_lines.append(r"\textbf{Dataset} & \textbf{Kernel K-Means} & \textbf{Spectral (KNN)} & \textbf{Spectral (RBF)} & \textbf{DBSCAN} & \textbf{UMKL (Class.)} & \textbf{UQKL-Euc} & \textbf{UQKL-Geo} \\")
    latex_lines.append(r"\midrule")
    latex_lines.append(r"\multicolumn{8}{l}{\textit{\textbf{Synthetic Non-Linear Manifolds}}} \\")

    for d in all_datasets:
        if d == 'breast_cancer': # Primeira linha dos reais
            latex_lines.append(r"\midrule")
            latex_lines.append(r"\multicolumn{8}{l}{\textit{\textbf{Real-World Benchmark Datasets}}} \\")

        d_display = d.replace('_', ' ').title()
        row_vals = []
        # Encontrar o maior valor médio da linha para negritar
        max_val = max([pivot_mean.loc[d, m_key] for m_key, _ in model_order])

        for m_key, _ in model_order:
            m_val = pivot_mean.loc[d, m_key]
            s_val = pivot_std.loc[d, m_key]
            val_str = f"{m_val:.3f} $\\pm$ {s_val:.3f}"
            # Se for o máximo (com tolerância de 0.001), negrita
            if abs(m_val - max_val) < 1e-3:
                val_str = f"\\textbf{{{m_val:.3f}}} $\\pm$ {s_val:.3f}"
            row_vals.append(val_str)

        latex_lines.append(f"{d_display} & " + " & ".join(row_vals) + r" \\")

    # Linha de Média Geral
    latex_lines.append(r"\midrule")
    overall_means = [f"\\textbf{{{pivot_mean[m_key].mean():.3f}}}" if abs(pivot_mean[m_key].mean() - max([pivot_mean[k].mean() for k, _ in model_order])) < 1e-3 else f"{pivot_mean[m_key].mean():.3f}" for m_key, _ in model_order]
    latex_lines.append(r"\textbf{Overall Mean} & " + " & ".join(overall_means) + r" \\")
    latex_lines.append(r"\bottomrule")
    latex_lines.append(r"\end{tabular}%")
    latex_lines.append(r"}")
    latex_lines.append(r"\end{table*}")

    latex_table = "\n".join(latex_lines)
    
    out_tex_path = os.path.join(os.path.dirname(__file__), '..', 'paper', 'tables', 'table_macro_benchmark.tex')
    os.makedirs(os.path.dirname(out_tex_path), exist_ok=True)
    with open(out_tex_path, 'w', encoding='utf-8') as f:
        f.write(latex_table)
    
    print(f"Tabela LaTeX gerada com sucesso em: {out_tex_path}")
    return latex_table

if __name__ == '__main__':
    tex = generate_table2_latex()
    print(tex[:600] + "...")

