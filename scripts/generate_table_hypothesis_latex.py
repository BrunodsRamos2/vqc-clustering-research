"""
Script para gerar a Tabela 5 (Pairwise Statistical Hypothesis Testing) em LaTeX.
Compara UQKL-Geo contra todos os 6 concorrentes sob protocolo de Shapiro-Wilk (t-test / Wilcoxon).
Salva em paper/tables/table_hypothesis_testing.tex.
"""

import os
import pandas as pd
import numpy as np
from scipy.stats import wilcoxon, ttest_rel, shapiro

def generate_table_hypothesis_latex():
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'results', 'statistical_benchmark', 'raw_data', 'runs_metrics_raw.csv')
    df = pd.read_csv(csv_path)

    # Selecionar melhor gamma por modelo e dataset com base em ARI médio
    best_configs = df.groupby(['dataset', 'model', 'gamma'])['ari'].mean().reset_index()
    idx_best = best_configs.groupby(['dataset', 'model'])['ari'].idxmax()
    best_gammas = best_configs.loc[idx_best][['dataset', 'model', 'gamma']]
    df_best = pd.merge(df, best_gammas, on=['dataset', 'model', 'gamma'])

    models = [
        ('kernel_kmeans', 'Kernel K-Means'),
        ('spectral_knn', 'Spectral (KNN)'),
        ('spectral_rbf', 'Spectral (RBF)'),
        ('dbscan', 'DBSCAN'),
        ('ukml_classical', 'UMKL (Class.)'),
        ('quantum_euclidean', 'UQKL-Euc')
    ]

    synthetic_datasets = ['moons', 'circles', 'three_circles', 'pinwheel_2d', 'blobs', 'varied']
    all_datasets = sorted(df['dataset'].unique(), key=lambda d: (d not in synthetic_datasets, d))

    latex_lines = []
    latex_lines.append(r"\begin{table*}[t!]")
    latex_lines.append(r"\centering")
    latex_lines.append(r"\caption{Pairwise statistical significance testing of \methodgeo\ against classical baselines and \methodeuc\ on Adjusted Rand Index (ARI) across $N=30$ independent runs. For each comparison, difference normality was pre-tested via Shapiro-Wilk ($p > 0.05$ invokes Paired Student's $t$-test; $p \le 0.05$ invokes Wilcoxon Signed-Rank test). Significance levels: $^{***}p < 0.001$, $^{**}p < 0.01$, $^{*}p < 0.05$, and $^{\text{ns}}p \ge 0.05$. Signs ($+$/$-$) denote whether \methodgeo\ achieved higher or lower mean performance.}")
    latex_lines.append(r"\label{tab:hypothesis_testing}")
    latex_lines.append(r"\small")
    latex_lines.append(r"\resizebox{\textwidth}{!}{%")
    latex_lines.append(r"\begin{tabular}{l c c c c c c}")
    latex_lines.append(r"\toprule")
    latex_lines.append(r"\textbf{Dataset} & \textbf{vs. Kernel K-Means} & \textbf{vs. Spectral (KNN)} & \textbf{vs. Spectral (RBF)} & \textbf{vs. DBSCAN} & \textbf{vs. UMKL (Class.)} & \textbf{vs. UQKL-Euc} \\")
    latex_lines.append(r"\midrule")
    latex_lines.append(r"\multicolumn{7}{l}{\textit{\textbf{Synthetic Non-Linear Manifolds}}} \\")

    for d in all_datasets:
        if d == 'breast_cancer':
            latex_lines.append(r"\midrule")
            latex_lines.append(r"\multicolumn{7}{l}{\textit{\textbf{Real-World Benchmark Datasets}}} \\")
        d_display = d.replace('_', ' ').title()
        row_vals = []
        sub_d = df_best[df_best['dataset'] == d]
        geo_runs = sub_d[sub_d['model'] == 'uqvl_ka_geodesic'].sort_values('seed')['ari'].values

        for m_key, _ in models:
            base_runs = sub_d[sub_d['model'] == m_key].sort_values('seed')['ari'].values
            diff = geo_runs - base_runs
            mean_diff = np.mean(diff)

            if np.all(diff == 0):
                p_val = 1.0
                sig = r"\text{ns}"
            else:
                p_norm = shapiro(diff)[1] if len(diff) >= 3 and np.std(diff) > 1e-8 else 0.0
                if p_norm > 0.05:
                    res = ttest_rel(geo_runs, base_runs)
                    p_val = res.pvalue
                else:
                    try:
                        res = wilcoxon(geo_runs, base_runs)
                        p_val = res.pvalue
                    except Exception:
                        p_val = 1.0

                if p_val < 0.001:
                    sig = r"^{***}"
                elif p_val < 0.01:
                    sig = r"^{**}"
                elif p_val < 0.05:
                    sig = r"^{*}"
                else:
                    sig = r"^{\text{ns}}"

            sign_str = "+" if mean_diff > 0.0005 else ("-" if mean_diff < -0.0005 else "=")
            cell_str = f"${sign_str} ({p_val:.1e}){sig}$" if p_val < 0.01 else f"${sign_str} ({p_val:.3f}){sig}$"
            if p_val == 1.0:
                cell_str = f"$= (1.000)^{{\\text{{ns}}}}$"
            row_vals.append(cell_str)

        latex_lines.append(f"{d_display} & " + " & ".join(row_vals) + r" \\")

    latex_lines.append(r"\bottomrule")
    latex_lines.append(r"\end{tabular}%")
    latex_lines.append(r"}")
    latex_lines.append(r"\end{table*}")

    out_path = os.path.join(os.path.dirname(__file__), '..', 'paper', 'tables', 'table_hypothesis_testing.tex')
    with open(out_path, 'w') as f:
        f.write('\n'.join(latex_lines) + '\n')

    print(f"Tabela de testes de hipótese gerada com sucesso em: {out_path}")

if __name__ == '__main__':
    generate_table_hypothesis_latex()

