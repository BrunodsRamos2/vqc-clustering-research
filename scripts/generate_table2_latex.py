"""
Script para exportar a Tabela 4 (Macro Benchmark) em formato LaTeX e CSV para inclusão direta no paper e validação.
Gera a tabela agregada de ARI (Média ± Desvio Padrão) nos 16 datasets para os 7 modelos comparados
sob o protocolo 100% não-supervisionado.
Salva em paper/tables/table_macro_benchmark.tex.
"""

import os
import pandas as pd
import numpy as np

def generate_table2_latex():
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

    stats = df.groupby(['dataset', 'model']).agg(
        ari_mean=('ari', 'mean'),
        ari_std=('ari', 'std')
    ).reset_index()

    model_order = [
        ('kernel_kmeans', r"\begin{tabular}[b]{@{}c@{}}\textbf{Kernel}\\\textbf{$K$-Means}\end{tabular}"),
        ('spectral_knn', r"\begin{tabular}[b]{@{}c@{}}\textbf{Spectral}\\\textbf{(KNN)}\end{tabular}"),
        ('spectral_rbf', r"\begin{tabular}[b]{@{}c@{}}\textbf{Spectral}\\\textbf{(RBF)}\end{tabular}"),
        ('dbscan', r"\textbf{DBSCAN}"),
        ('ukml_classical', r"\begin{tabular}[b]{@{}c@{}}\textbf{UMKL}\\\textbf{(Class.)}\end{tabular}"),
        ('quantum_euclidean', r"\begin{tabular}[b]{@{}c@{}}\textbf{UQKL}\\\textbf{-Euc}\end{tabular}"),
        ('uqvl_ka_geodesic', r"\begin{tabular}[b]{@{}c@{}}\textbf{UQKL}\\\textbf{-Geo}\end{tabular}")
    ]

    synthetic_datasets = ['blobs', 'circles', 'moons', 'pinwheel_2d', 'three_circles', 'varied']
    real_datasets = ['breast_cancer', 'digits', 'ecoli', 'glass', 'ionosphere', 'iris', 'parkinsons', 'sonar', 'vehicle', 'wine']

    pivot_mean = stats.pivot(index='dataset', columns='model', values='ari_mean')
    pivot_std = stats.pivot(index='dataset', columns='model', values='ari_std')

    latex_lines = []
    latex_lines.append(r"\begin{table}[!htbp]")
    latex_lines.append(r"\centering")
    latex_lines.append(r"\caption{Quantitative benchmark of clustering performance (Adjusted Rand Index, $\text{ARI} = \mu \pm \sigma$) across 16 benchmark datasets ($N=30$ independent runs per model) under strictly unsupervised heuristics. Bold indicates the highest mean performance for each dataset.}")
    latex_lines.append(r"\label{tab:macro_benchmark_ari}")
    latex_lines.append(r"\small")
    latex_lines.append(r"\renewcommand{\arraystretch}{0.95}")
    latex_lines.append(r"\resizebox{\textwidth}{!}{%")
    latex_lines.append(r"\setlength{\tabcolsep}{3.0pt}")
    latex_lines.append(r"\begin{tabular}{@{} l c c c c c c c @{}}")
    latex_lines.append(r"\toprule")
    
    headers = [r"\textbf{Dataset}"] + [hdr for _, hdr in model_order]
    latex_lines.append(" & ".join(headers) + r" \\")
    latex_lines.append(r"\midrule")
    latex_lines.append(r"\multicolumn{8}{@{}l}{\textit{\textbf{Synthetic Non-Linear Manifolds}}} \\")

    all_datasets = synthetic_datasets + real_datasets
    for d in all_datasets:
        if d == 'breast_cancer':
            latex_lines.append(r"\midrule")
            latex_lines.append(r"\multicolumn{8}{@{}l}{\textit{\textbf{Real-World Benchmark Datasets}}} \\")

        d_display = d.replace('_', ' ').title()
        if d_display == 'Pinwheel 2D' or d_display == 'Pinwheel 2d':
            d_display = 'Pinwheel 2D'

        row_vals = []
        max_val = max([pivot_mean.loc[d, m_key] for m_key, _ in model_order])

        for m_key, _ in model_order:
            m_val = pivot_mean.loc[d, m_key]
            s_val = pivot_std.loc[d, m_key]
            if abs(m_val - max_val) < 1e-3:
                val_str = f"\\textbf{{{m_val:.3f}}} $\\pm$ {s_val:.3f}"
            else:
                val_str = f"{m_val:.3f} $\\pm$ {s_val:.3f}"
            row_vals.append(val_str)

        latex_lines.append(f"{d_display} & " + " & ".join(row_vals) + r" \\")

    # Linhas de Médias por Categoria
    latex_lines.append(r"\midrule")
    
    # Synthetic Mean
    syn_means = [pivot_mean.loc[synthetic_datasets, m_key].mean() for m_key, _ in model_order]
    max_syn = max(syn_means)
    syn_strs = [f"\\textbf{{{v:.3f}}}" if abs(v - max_syn) < 1e-3 else f"{v:.3f}" for v in syn_means]
    latex_lines.append(r"\textbf{Synthetic Mean} & " + " & ".join(syn_strs) + r" \\")

    # Real-World Mean
    real_means = [pivot_mean.loc[real_datasets, m_key].mean() for m_key, _ in model_order]
    max_real = max(real_means)
    real_strs = [f"\\textbf{{{v:.3f}}}" if abs(v - max_real) < 1e-3 else f"{v:.3f}" for v in real_means]
    latex_lines.append(r"\textbf{Real-World Mean} & " + " & ".join(real_strs) + r" \\")

    # Global Mean
    glob_means = [pivot_mean.loc[all_datasets, m_key].mean() for m_key, _ in model_order]
    max_glob = max(glob_means)
    glob_strs = [f"\\textbf{{{v:.3f}}}" if abs(v - max_glob) < 1e-3 else f"{v:.3f}" for v in glob_means]
    latex_lines.append(r"\textbf{Global Mean} & " + " & ".join(glob_strs) + r" \\")

    latex_lines.append(r"\bottomrule")
    latex_lines.append(r"\end{tabular}%")
    latex_lines.append(r"}")
    latex_lines.append(r"\end{table}")

    latex_table = "\n".join(latex_lines)
    out_tex_path = os.path.join(base_dir, '..', 'paper', 'tables', 'table_macro_benchmark.tex')
    with open(out_tex_path, 'w', encoding='utf-8') as f:
        f.write(latex_table)

    print(f"Tabela LaTeX gerada com sucesso em: {out_tex_path}")
    print(f"Global Means: " + ", ".join([f"{k}: {v:.4f}" for (k, _), v in zip(model_order, glob_means)]))
    return latex_table

if __name__ == '__main__':
    generate_table2_latex()
