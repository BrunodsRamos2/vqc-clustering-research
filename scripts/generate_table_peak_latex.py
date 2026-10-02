"""
Script para exportar a Tabela 5 (Peak Clustering Performance - Max ARI) por dataset e modelo em formato LaTeX.
Calcula o pico de ARI atingido ao longo das N=30 inicializações estocásticas sob o protocolo não-supervisionado.
Salva em paper/tables/table_peak_benchmark.tex.
"""

import os
import pandas as pd
import numpy as np

def generate_table_peak_latex():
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

    peak_ari = df.groupby(['dataset', 'model'])['ari'].max().unstack()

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

    latex_lines = []
    latex_lines.append(r"\begin{table}[!htbp]")
    latex_lines.append(r"\centering")
    latex_lines.append(r"\caption{Peak clustering performance ($\text{Max ARI}$) across the 16 benchmark datasets ($N=30$ independent runs per model) under strictly unsupervised heuristics. Bold indicates the highest peak score for each dataset.}")
    latex_lines.append(r"\label{tab:peak_benchmark_ari}")
    latex_lines.append(r"\small")
    latex_lines.append(r"\resizebox{\textwidth}{!}{%")
    latex_lines.append(r"\setlength{\tabcolsep}{3.5pt}")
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
        max_val = max([peak_ari.loc[d, m_key] for m_key, _ in model_order])

        for m_key, _ in model_order:
            val = peak_ari.loc[d, m_key]
            if abs(val - max_val) < 1e-3:
                val_str = f"\\textbf{{{val:.3f}}}"
            else:
                val_str = f"{val:.3f}"
            row_vals.append(val_str)

        latex_lines.append(f"{d_display} & " + " & ".join(row_vals) + r" \\")

    # Linhas de Médias por Categoria
    latex_lines.append(r"\midrule")
    
    # Synthetic Mean
    syn_means = [peak_ari.loc[synthetic_datasets, m_key].mean() for m_key, _ in model_order]
    max_syn = max(syn_means)
    syn_strs = [f"\\textbf{{{v:.3f}}}" if abs(v - max_syn) < 1e-3 else f"{v:.3f}" for v in syn_means]
    latex_lines.append(r"\textbf{Synthetic Mean} & " + " & ".join(syn_strs) + r" \\")

    # Real-World Mean
    real_means = [peak_ari.loc[real_datasets, m_key].mean() for m_key, _ in model_order]
    max_real = max(real_means)
    real_strs = [f"\\textbf{{{v:.3f}}}" if abs(v - max_real) < 1e-3 else f"{v:.3f}" for v in real_means]
    latex_lines.append(r"\textbf{Real-World Mean} & " + " & ".join(real_strs) + r" \\")

    # Global Mean
    glob_means = [peak_ari.loc[all_datasets, m_key].mean() for m_key, _ in model_order]
    max_glob = max(glob_means)
    glob_strs = [f"\\textbf{{{v:.3f}}}" if abs(v - max_glob) < 1e-3 else f"{v:.3f}" for v in glob_means]
    latex_lines.append(r"\textbf{Global Mean} & " + " & ".join(glob_strs) + r" \\")

    latex_lines.append(r"\bottomrule")
    latex_lines.append(r"\end{tabular}%")
    latex_lines.append(r"}")
    latex_lines.append(r"\end{table}")

    latex_table = "\n".join(latex_lines)
    out_tex_path = os.path.join(base_dir, '..', 'paper', 'tables', 'table_peak_benchmark.tex')
    with open(out_tex_path, 'w', encoding='utf-8') as f:
        f.write(latex_table)

    print(f"Tabela LaTeX de picos gerada com sucesso em: {out_tex_path}")
    print(f"Peak Global Means: " + ", ".join([f"{k}: {v:.4f}" for (k, _), v in zip(model_order, glob_means)]))
    return latex_table

if __name__ == '__main__':
    generate_table_peak_latex()
