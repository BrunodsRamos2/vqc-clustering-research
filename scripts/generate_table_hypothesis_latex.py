import os
import pandas as pd
import numpy as np
from scipy.stats import wilcoxon, ttest_rel, shapiro

def generate_table_hypothesis_latex():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_unsupervised = os.path.join(base_dir, '..', 'results', 'statistical_benchmark', 'raw_data', 'runs_metrics_unsupervised.csv')
    csv_raw = os.path.join(base_dir, '..', 'results', 'statistical_benchmark', 'raw_data', 'runs_metrics_raw.csv')

    if os.path.exists(csv_unsupervised):
        print(f"Carregando dados canônicos não-supervisionados de: {csv_unsupervised}")
        df_best = pd.read_csv(csv_unsupervised)
    else:
        print(f"Aviso: {csv_unsupervised} não encontrado. Filtrando de {csv_raw}...")
        df = pd.read_csv(csv_raw)
        df_best = df[(df['gamma'] == 10.0) | (df['model'].isin(['kernel_kmeans', 'spectral_rbf', 'dbscan', 'spectral_knn']))]

    models = [
        ('kernel_kmeans', r"\begin{tabular}[b]{@{}c@{}}\textbf{vs. Kernel}\\\textbf{$K$-Means}\end{tabular}"),
        ('spectral_knn', r"\begin{tabular}[b]{@{}c@{}}\textbf{vs. Spectral}\\\textbf{(KNN)}\end{tabular}"),
        ('spectral_rbf', r"\begin{tabular}[b]{@{}c@{}}\textbf{vs. Spectral}\\\textbf{(RBF)}\end{tabular}"),
        ('dbscan', r"\begin{tabular}[b]{@{}c@{}}\textbf{vs.}\\\textbf{DBSCAN}\end{tabular}"),
        ('ukml_classical', r"\begin{tabular}[b]{@{}c@{}}\textbf{vs. UMKL}\\\textbf{(Class.)}\end{tabular}"),
        ('quantum_euclidean', r"\begin{tabular}[b]{@{}c@{}}\textbf{vs. UQKL}\\\textbf{-Euc}\end{tabular}")
    ]

    synthetic_datasets = ['blobs', 'circles', 'moons', 'pinwheel_2d', 'three_circles', 'varied']
    real_datasets = ['breast_cancer', 'digits', 'ecoli', 'glass', 'ionosphere', 'iris', 'parkinsons', 'sonar', 'vehicle', 'wine']

    latex_lines = []
    latex_lines.append(r"\begin{table}[!htb]")
    latex_lines.append(r"\centering")
    latex_lines.append(r"\caption{Intra-dataset stability and pairwise significance testing of \methodgeo\ against classical baselines and \methodeuc\ on ARI across 30 stochastic initializations with Holm-Bonferroni FWER correction per dataset ($m=6$; $^{***}p_{\text{adj}} < 0.001$, $^{**}p_{\text{adj}} < 0.01$, $^{*}p_{\text{adj}} < 0.05$, $^{\text{ns}}p_{\text{adj}} \ge 0.05$). Signs ($+$/$-$) denote whether \methodgeo\ achieved higher or lower mean performance.}")
    latex_lines.append(r"\label{tab:hypothesis_testing}")
    latex_lines.append(r"\small")
    latex_lines.append(r"\renewcommand{\arraystretch}{0.92}")
    latex_lines.append(r"\resizebox{\textwidth}{!}{%")
    latex_lines.append(r"\setlength{\tabcolsep}{2.5pt}")
    latex_lines.append(r"\medmuskip=0mu")
    latex_lines.append(r"\begin{tabular}{@{} l c c c c c c @{}}")
    latex_lines.append(r"\toprule")
    
    headers = [r"\textbf{Dataset}"] + [hdr for _, hdr in models]
    latex_lines.append(" & ".join(headers) + r" \\")
    latex_lines.append(r"\midrule")
    latex_lines.append(r"\multicolumn{7}{@{}l}{\textit{\textbf{Synthetic Non-Linear Manifolds}}} \\")

    wins, ties, losses = 0, 0, 0

    all_datasets = synthetic_datasets + real_datasets
    for d in all_datasets:
        if d == 'breast_cancer':
            latex_lines.append(r"\midrule")
            latex_lines.append(r"\multicolumn{7}{@{}l}{\textit{\textbf{Real-World Benchmark Datasets}}} \\")
            
        d_display = d.replace('_', ' ').title()
        if d_display == 'Pinwheel 2D' or d_display == 'Pinwheel 2d':
            d_display = 'Pinwheel 2D'
            
        sub_d = df_best[df_best['dataset'] == d]
        geo_runs = sub_d[sub_d['model'] == 'uqvl_ka_geodesic'].sort_values('seed')['ari'].values

        # 1. Coleta os p-valores brutos e sinais para os 6 modelos
        d_results = []
        for m_key, _ in models:
            base_runs = sub_d[sub_d['model'] == m_key].sort_values('seed')['ari'].values
            diff = geo_runs - base_runs
            mean_diff = np.mean(diff)

            if np.all(np.abs(diff) < 1e-9):
                p_raw = 1.0
            else:
                p_norm = shapiro(diff)[1] if len(diff) >= 3 and np.std(diff) > 1e-8 else 0.0
                if p_norm > 0.05:
                    res = ttest_rel(geo_runs, base_runs)
                    p_raw = res.pvalue
                else:
                    try:
                        res = wilcoxon(geo_runs, base_runs)
                        p_raw = res.pvalue
                    except Exception:
                        p_raw = 1.0

            sign_str = "+" if mean_diff > 0.0005 else ("-" if mean_diff < -0.0005 else "=")
            d_results.append({
                'model': m_key,
                'p_raw': p_raw,
                'sign': sign_str
            })

        # 2. Aplica correção step-down de Holm-Bonferroni dentro da família de hipóteses do dataset (m=6)
        m_count = len(d_results)
        sorted_indices = sorted(range(m_count), key=lambda idx: d_results[idx]['p_raw'])
        
        running_max = 0.0
        for rank_pos, orig_idx in enumerate(sorted_indices):
            multiplier = m_count - rank_pos
            p_adj = min(1.0, d_results[orig_idx]['p_raw'] * multiplier)
            running_max = max(running_max, p_adj)
            d_results[orig_idx]['p_holm'] = running_max

        # 3. Formata células em ordem original dos modelos
        row_vals = []
        for res_dict in d_results:
            p_val = res_dict['p_holm']
            sign_str = res_dict['sign']

            if p_val < 0.001:
                sig = r"^{***}"
            elif p_val < 0.01:
                sig = r"^{**}"
            elif p_val < 0.05:
                sig = r"^{*}"
            else:
                sig = r"^{\text{ns}}"

            if sign_str == "+":
                if p_val < 0.05:
                    wins += 1
                else:
                    ties += 1
            elif sign_str == "-":
                if p_val < 0.05:
                    losses += 1
                else:
                    ties += 1
            else:
                ties += 1

            if sign_str == "=":
                cell_str = f"$= ({p_val:.3f})^{{\\text{{ns}}}}$" if p_val < 1.0 else f"$= (1.000)^{{\\text{{ns}}}}$"
            else:
                if p_val >= 0.999:
                    cell_str = f"${sign_str} (1.000)^{{\\text{{ns}}}}$"
                elif p_val < 0.01:
                    cell_str = f"${sign_str} ({p_val:.1e}){sig}$"
                else:
                    cell_str = f"${sign_str} ({p_val:.3f}){sig}$"
                
            row_vals.append(cell_str)

        latex_lines.append(f"{d_display} & " + " & ".join(row_vals) + r" \\")

    latex_lines.append(r"\bottomrule")
    latex_lines.append(r"\end{tabular}%")
    latex_lines.append(r"}")
    latex_lines.append(r"\end{table}")

    out_path = os.path.join(base_dir, '..', 'paper', 'tables', 'table_hypothesis_testing.tex')
    with open(out_path, 'w') as f:
        f.write('\n'.join(latex_lines) + '\n')

    print(f"Tabela de testes de hipótese gerada com sucesso em: {out_path}")
    print(f"Total de Comparações (96) com Correção de Holm: {wins} Vitórias Significantes (p_adj < 0.05), {ties} Empates (ns), {losses} Derrotas Significantes (p_adj < 0.05)")

if __name__ == '__main__':
    generate_table_hypothesis_latex()
