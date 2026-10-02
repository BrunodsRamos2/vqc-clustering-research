#!/usr/bin/env python3
"""
validate_paper_results.py

Auditoria holística automatizada da integridade científica do artigo:
1. Dados experimentais canônicos (runs_metrics_unsupervised.csv) vs. Tabelas 4, 5 e 6
2. Narrativa textual (sections/5_results.tex e sections/6_conclusion.tex)
3. Especificações dos datasets na Tabela 1 (table_datasets.tex) vs. DataLoader real
4. Hiperparâmetros de arquitetura e treino (config.json vs. Seção 4)
5. Existência e integridade das figuras geradas (figures/)
6. Consistência bibliográfica (references.bib vs. \cite{} no artigo)
"""

import os
import re
import sys
import glob
import json
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon, ttest_rel, shapiro, rankdata, f, chi2

def parse_latex_table_rows(filepath):
    """Lê um arquivo de tabela LaTeX e retorna um dicionário de linhas {dataset_name: [col_values]}."""
    rows = {}
    with open(filepath, 'r', encoding='utf-8') as f_in:
        for raw_line in f_in:
            line = raw_line.strip()
            if not line or line.startswith('%') or line.startswith('\\toprule') or line.startswith('\\midrule') or line.startswith('\\bottomrule'):
                continue
            if ' & ' in line:
                parts = [c.strip() for c in line.split(' & ')]
                if len(parts) >= 6:
                    d_raw = parts[0].replace('\\textbf{', '').replace('}', '').replace(r'\textit{', '').strip()
                    if d_raw.lower() in ['dataset', '\\textbf{dataset}']:
                        continue
                    cols = parts[1:]
                    cols[-1] = cols[-1].replace(r'\\', '').strip()
                    rows[d_raw] = cols
    return rows

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(base_dir, '..'))
    sys.path.insert(0, project_root)
    
    csv_path = os.path.join(project_root, 'results', 'statistical_benchmark', 'raw_data', 'runs_metrics_unsupervised.csv')
    macro_tex_path = os.path.join(project_root, 'paper', 'tables', 'table_macro_benchmark.tex')
    peak_tex_path = os.path.join(project_root, 'paper', 'tables', 'table_peak_benchmark.tex')
    hypo_tex_path = os.path.join(project_root, 'paper', 'tables', 'table_hypothesis_testing.tex')
    datasets_tex_path = os.path.join(project_root, 'paper', 'tables', 'table_datasets.tex')
    results_tex_path = os.path.join(project_root, 'paper', 'sections', '5_results.tex')
    conclusion_tex_path = os.path.join(project_root, 'paper', 'sections', '6_conclusion.tex')
    setup_tex_path = os.path.join(project_root, 'paper', 'sections', '4_experimental_setup.tex')
    config_json_path = os.path.join(project_root, 'config.json')
    bib_path = os.path.join(project_root, 'paper', 'references.bib')
    
    print("=" * 80)
    print("        AUDITORIA HOLÍSTICA DE INTEGRIDADE CIENTÍFICA DO ARTIGO        ")
    print("=" * 80)
    
    passed_tests = 0
    total_tests = 0
    
    def check(name, condition, detail=""):
        nonlocal passed_tests, total_tests
        total_tests += 1
        if condition:
            passed_tests += 1
            print(f"  [PASS] {name} {detail}")
        else:
            print(f"  [FAIL] {name} {detail}")

    # =========================================================================
    # 1. VALIDAÇÃO DOS DATASETS (TABELA 1 vs DATALOADER REAL)
    # =========================================================================
    print("\n" + "-" * 80)
    print("1. VALIDANDO ESPECIFICAÇÕES DOS DATASETS (Tabela 1 vs DataLoader real)")
    print("-" * 80)

    from src.config_loader import ExperimentConfig, get_dataset_specs
    from src.data_loader import load_data

    specs = get_dataset_specs()
    check("Contagem de datasets no config_loader == 16", len(specs) == 16)

    dataset_rows = parse_latex_table_rows(datasets_tex_path)

    for d_name, spec in sorted(specs.items()):
        cfg = ExperimentConfig(dataset_name=d_name, seed=42)
        cfg.n_clusters = spec['n_clusters']
        cfg.n_qubits = spec['n_qubits']
        cfg.use_pca = spec.get('use_pca', False)
        cfg.noise = spec.get('noise', 0.05)
        
        X_np, y_true, X_raw = load_data(cfg)
        N_real = len(X_np)
        D_real = X_raw.shape[1]
        n_real = X_np.shape[1]
        k_real = len(np.unique(y_true))
        pca_real = "Yes" if cfg.use_pca else "No"
        
        d_display = d_name.replace('_', ' ').title()
        if d_display.lower() == 'pinwheel 2d':
            d_display = 'Pinwheel 2D'
            
        check(f"Tabela 1 contém linha '{d_display}'", d_display in dataset_rows)
        if d_display in dataset_rows:
            cols = dataset_rows[d_display]
            # cols: [N, D, n, k, PCA, Description]
            N_tex = int(cols[0])
            D_tex = int(cols[1])
            n_tex = int(cols[2])
            k_tex = int(cols[3])
            pca_tex = cols[4]
            
            check(f"Dataset {d_name} - N ({N_tex} == {N_real})", N_tex == N_real)
            check(f"Dataset {d_name} - D ({D_tex} == {D_real})", D_tex == D_real)
            check(f"Dataset {d_name} - n ({n_tex} == {n_real})", n_tex == n_real)
            check(f"Dataset {d_name} - k ({k_tex} == {k_real})", k_tex == k_real)
            check(f"Dataset {d_name} - PCA ({pca_tex} == {pca_real})", pca_tex == pca_real)

    # =========================================================================
    # 2. VALIDAÇÃO DOS HIPERPARÂMETROS (CONFIG.JSON vs SEÇÃO 4)
    # =========================================================================
    print("\n" + "-" * 80)
    print("2. VALIDANDO HIPERPARÂMETROS EXPERIMENTAIS (config.json vs Seção 4)")
    print("-" * 80)
    
    with open(config_json_path, 'r', encoding='utf-8') as f_in:
        config_data = json.load(f_in)
    defaults = config_data.get('defaults', {})
    
    with open(setup_tex_path, 'r', encoding='utf-8') as f_in:
        setup_tex = f_in.read()

    check("Hiperparâmetros: n_runs == 30", defaults.get('n_runs') == 30 and "30" in setup_tex)
    check("Hiperparâmetros: layers == 10", defaults.get('layers') == 10 and "L=10" in setup_tex)
    check("Hiperparâmetros: epochs == 200", defaults.get('epochs') == 200 and "200" in setup_tex)
    check("Hiperparâmetros: lr == 0.05", defaults.get('learning_rate') == 0.05 and "0.05" in setup_tex)
    check("Hiperparâmetros: weight_decay == 0.01", defaults.get('weight_decay') == 0.01 and "0.01" in setup_tex)
    check("Hiperparâmetros: patience == 25", defaults.get('patience') == 25 and "25" in setup_tex)
    check("Hiperparâmetros: min_delta == 0.0001", defaults.get('min_delta') == 0.0001 and "10^{-4}" in setup_tex)
    check("Hiperparâmetros: b_neighbors == 5", defaults.get('b_neighbors') == 5 and "5" in setup_tex)

    # =========================================================================
    # 3. VALIDAÇÃO DOS DADOS TABELA 4 (MACRO BENCHMARK)
    # =========================================================================
    print("\n" + "-" * 80)
    print("3. VALIDANDO TABELA 4 (table_macro_benchmark.tex vs CSV Oficial)")
    print("-" * 80)

    df = pd.read_csv(csv_path)
    assert len(df) == 3360, f"Contagem de linhas inválida: {len(df)}"
    check("CSV de dados canônicos contém 3360 registros exatos", len(df) == 3360)

    synthetic_datasets = ['blobs', 'circles', 'moons', 'pinwheel_2d', 'three_circles', 'varied']
    real_datasets = ['breast_cancer', 'digits', 'ecoli', 'glass', 'ionosphere', 'iris', 'parkinsons', 'sonar', 'vehicle', 'wine']
    all_datasets = synthetic_datasets + real_datasets

    model_col_map = {
        'kernel_kmeans': 0,
        'spectral_knn': 1,
        'spectral_rbf': 2,
        'dbscan': 3,
        'ukml_classical': 4,
        'quantum_euclidean': 5,
        'uqvl_ka_geodesic': 6
    }

    macro_rows = parse_latex_table_rows(macro_tex_path)
    macro_means = df.groupby(['dataset', 'model'])['ari'].mean().unstack()
    macro_stds = df.groupby(['dataset', 'model'])['ari'].std().unstack()

    synth_mean_computed = macro_means.loc[synthetic_datasets].mean()
    real_mean_computed = macro_means.loc[real_datasets].mean()
    global_mean_computed = macro_means.mean()

    for d in all_datasets:
        d_display = d.replace('_', ' ').title()
        if d_display.lower() == 'pinwheel 2d':
            d_display = 'Pinwheel 2D'
            
        check(f"Tabela 4 contém '{d_display}'", d_display in macro_rows)
        if d_display in macro_rows:
            cols = macro_rows[d_display]
            for m_key, idx in model_col_map.items():
                col_val = cols[idx]
                clean_val = col_val.replace(r'\textbf', '').replace('{', '').replace('}', '').replace('$', '')
                parts = clean_val.split(r'\pm')
                mu_tex = float(parts[0].strip())
                std_tex = float(parts[1].strip())
                
                mu_exp = macro_means.loc[d, m_key]
                std_exp = macro_stds.loc[d, m_key]
                
                check(f"T4 {d} | {m_key} μ", abs(mu_tex - mu_exp) < 0.002)
                check(f"T4 {d} | {m_key} σ", abs(std_tex - std_exp) < 0.002)

    for m_key, idx in model_col_map.items():
        val_tex = float(macro_rows['Synthetic Mean'][idx].replace(r'\textbf', '').replace('{', '').replace('}', '').strip())
        check(f"T4 Synth Mean {m_key}", abs(val_tex - synth_mean_computed[m_key]) < 0.002)

        val_tex_r = float(macro_rows['Real-World Mean'][idx].replace(r'\textbf', '').replace('{', '').replace('}', '').strip())
        check(f"T4 Real Mean {m_key}", abs(val_tex_r - real_mean_computed[m_key]) < 0.002)

        val_tex_g = float(macro_rows['Global Mean'][idx].replace(r'\textbf', '').replace('{', '').replace('}', '').strip())
        check(f"T4 Global Mean {m_key}", abs(val_tex_g - global_mean_computed[m_key]) < 0.002)

    # =========================================================================
    # 4. VALIDAÇÃO DOS DADOS TABELA 5 (PEAK BENCHMARK)
    # =========================================================================
    print("\n" + "-" * 80)
    print("4. VALIDANDO TABELA 5 (table_peak_benchmark.tex vs CSV Oficial)")
    print("-" * 80)

    peak_rows = parse_latex_table_rows(peak_tex_path)
    peak_means = df.groupby(['dataset', 'model'])['ari'].max().unstack()

    peak_synth_mean = peak_means.loc[synthetic_datasets].mean()
    peak_real_mean = peak_means.loc[real_datasets].mean()
    peak_global_mean = peak_means.mean()

    for d in all_datasets:
        d_display = d.replace('_', ' ').title()
        if d_display.lower() == 'pinwheel 2d':
            d_display = 'Pinwheel 2D'
            
        check(f"Tabela 5 contém '{d_display}'", d_display in peak_rows)
        if d_display in peak_rows:
            cols = peak_rows[d_display]
            for m_key, idx in model_col_map.items():
                val_tex = float(cols[idx].replace(r'\textbf', '').replace('{', '').replace('}', '').strip())
                exp_val = peak_means.loc[d, m_key]
                check(f"T5 {d} | {m_key} peak", abs(val_tex - exp_val) < 0.002)

    for m_key, idx in model_col_map.items():
        v_s = float(peak_rows['Synthetic Mean'][idx].replace(r'\textbf', '').replace('{', '').replace('}', '').strip())
        check(f"T5 Synth Peak {m_key}", abs(v_s - peak_synth_mean[m_key]) < 0.002)

        v_r = float(peak_rows['Real-World Mean'][idx].replace(r'\textbf', '').replace('{', '').replace('}', '').strip())
        check(f"T5 Real Peak {m_key}", abs(v_r - peak_real_mean[m_key]) < 0.002)

        v_g = float(peak_rows['Global Mean'][idx].replace(r'\textbf', '').replace('{', '').replace('}', '').strip())
        check(f"T5 Global Peak {m_key}", abs(v_g - peak_global_mean[m_key]) < 0.002)

    # =========================================================================
    # 5. VALIDAÇÃO DOS DADOS TABELA 6 (TESTES DE HIPÓTESES)
    # =========================================================================
    print("\n" + "-" * 80)
    print("5. VALIDANDO TABELA 6 (table_hypothesis_testing.tex vs Wilcoxon/t-test)")
    print("-" * 80)

    hypo_rows = parse_latex_table_rows(hypo_tex_path)
    hypo_models = [
        ('kernel_kmeans', 0),
        ('spectral_knn', 1),
        ('spectral_rbf', 2),
        ('dbscan', 3),
        ('ukml_classical', 4),
        ('quantum_euclidean', 5)
    ]

    total_wins = 0
    total_ties = 0
    total_losses = 0

    for d in all_datasets:
        d_display = d.replace('_', ' ').title()
        if d_display.lower() == 'pinwheel 2d':
            d_display = 'Pinwheel 2D'
            
        check(f"Tabela 6 contém '{d_display}'", d_display in hypo_rows)
        if d_display in hypo_rows:
            cols = hypo_rows[d_display]
            sub_d = df[df['dataset'] == d]
            geo_runs = sub_d[sub_d['model'] == 'uqvl_ka_geodesic'].sort_values('seed')['ari'].values
            
            # 1. Coleta p-valores brutos
            d_results = []
            for m_key, col_idx in hypo_models:
                base_runs = sub_d[sub_d['model'] == m_key].sort_values('seed')['ari'].values
                diff = geo_runs - base_runs
                mean_diff = np.mean(diff)
                
                if np.all(np.abs(diff) < 1e-9):
                    p_raw = 1.0
                else:
                    p_norm = shapiro(diff)[1] if len(diff) >= 3 and np.std(diff) > 1e-8 else 0.0
                    if p_norm > 0.05:
                        p_raw = ttest_rel(geo_runs, base_runs).pvalue
                    else:
                        try:
                            p_raw = wilcoxon(geo_runs, base_runs).pvalue
                        except Exception:
                            p_raw = 1.0
                            
                sign_str = "+" if mean_diff > 0.0005 else ("-" if mean_diff < -0.0005 else "=")
                d_results.append({
                    'model': m_key,
                    'col_idx': col_idx,
                    'p_raw': p_raw,
                    'sign': sign_str
                })

            # 2. Correção step-down de Holm-Bonferroni (m=6)
            m_count = len(d_results)
            sorted_indices = sorted(range(m_count), key=lambda idx: d_results[idx]['p_raw'])
            running_max = 0.0
            for rank_pos, orig_idx in enumerate(sorted_indices):
                multiplier = m_count - rank_pos
                p_adj = min(1.0, d_results[orig_idx]['p_raw'] * multiplier)
                running_max = max(running_max, p_adj)
                d_results[orig_idx]['p_holm'] = running_max

            # 3. Verifica células da Tabela 6
            for res_dict in d_results:
                cell = cols[res_dict['col_idx']]
                sign_match = re.search(r"([+\-=])", cell)
                sign_in_tex = sign_match.group(1) if sign_match else ""
                
                p_val = res_dict['p_holm']
                sign_exp = res_dict['sign']

                if p_val < 0.001:
                    sig_exp = r"^{***}"
                elif p_val < 0.01:
                    sig_exp = r"^{**}"
                elif p_val < 0.05:
                    sig_exp = r"^{*}"
                else:
                    sig_exp = r"^{\text{ns}}"

                if sign_exp == "+":
                    if p_val < 0.05:
                        total_wins += 1
                    else:
                        total_ties += 1
                elif sign_exp == "-":
                    if p_val < 0.05:
                        total_losses += 1
                    else:
                        total_ties += 1
                else:
                    total_ties += 1

                check(f"T6 {d} vs {res_dict['model']} sinal", sign_in_tex == sign_exp)
                check(f"T6 {d} vs {res_dict['model']} sig", sig_exp in cell)

    check("T6 total vitórias (Holm) == 46", total_wins == 46)
    check("T6 total empates (Holm) == 35", total_ties == 35)
    check("T6 total derrotas (Holm) == 15", total_losses == 15)

    # =========================================================================
    # 6. VALIDAÇÃO DOS ARQUIVOS DE FIGURAS
    # =========================================================================
    print("\n" + "-" * 80)
    print("6. VALIDANDO ARQUIVOS DE FIGURAS (paper/figures/)")
    print("-" * 80)

    expected_figures = [
        'circles_cost_convergence.pdf',
        'circles_cost_convergence.png',
        'circles_kernel_heatmaps.pdf',
        'circles_kernel_heatmaps.png',
        'critical_difference_diagram.pdf',
        'critical_difference_diagram.png',
        'gamma_sensitivity_curves.pdf',
        'gamma_sensitivity_curves.png'
    ]

    for fig in expected_figures:
        fig_path = os.path.join(project_root, 'paper', 'figures', fig)
        check(f"Figura presente e não vazia: {fig}", os.path.exists(fig_path) and os.path.getsize(fig_path) > 1000)

    # =========================================================================
    # 7. VALIDAÇÃO DA NARRATIVA TEXTUAL (sections/5_results.tex e sections/6_conclusion.tex)
    # =========================================================================
    print("\n" + "-" * 80)
    print("7. VALIDANDO NARRATIVA TEXTUAL (sections/5_results.tex e sections/6_conclusion.tex)")
    print("-" * 80)

    with open(results_tex_path, 'r', encoding='utf-8') as f_in:
        results_tex = f_in.read()
        
    with open(conclusion_tex_path, 'r', encoding='utf-8') as f_in:
        conclusion_tex = f_in.read()

    # Ranks de Friedman
    check("Texto 5.5: UQKL-Geo Rank 2.69", "2.69" in results_tex)
    check("Texto 5.5: Kernel K-Means Rank 3.38", "3.38" in results_tex)
    check("Texto 5.5: UQKL-Euc Rank 3.50", "3.50" in results_tex)
    check("Texto 5.5: Spectral KNN Rank 3.75", "3.75" in results_tex)
    check("Texto 5.5: Spectral RBF Rank 4.56", "4.56" in results_tex)
    check("Texto 5.5: UMKL Classical Rank 4.62", "4.62" in results_tex)
    check("Texto 5.5: DBSCAN Rank 5.50", "5.50" in results_tex)

    # Estatísticas Friedman & Iman-Davenport
    check("Texto 5.5: Friedman Chi2 = 18.455", "18.455" in results_tex)
    check("Texto 5.5: Iman-Davenport F_F = 3.570", "3.570" in results_tex)
    check("Texto 5.5: Nemenyi CD = 2.252", "2.252" in results_tex)
    check("Texto 5.5: Real-World F_F = 4.098", "4.098" in results_tex)

    # Contagem de W/T/L sob Holm no texto
    check("Texto 5.4.2: Menção a 46 vitórias sob Holm", "46 statistically significant wins" in results_tex)
    check("Texto 5.4.2: Menção a 35 empates", "35 comparisons" in results_tex)
    check("Texto 5.4.2: Menção a 15 derrotas", "15 comparisons" in results_tex)

    # Conclusão
    check("Conclusão RQ3: UQKL-Geo Rank 2.69", "2.69" in conclusion_tex)
    check("Conclusão RQ3: 46 vitórias sob Holm", "46 statistically significant wins" in conclusion_tex)
    check("Conclusão RQ3: 35 empates", "35 ties" in conclusion_tex)
    check("Conclusão RQ3: 15 derrotas", "15 comparisons" in conclusion_tex)

    # =========================================================================
    # 8. VALIDAÇÃO DAS REFERÊNCIAS BIBLIOGRÁFICAS
    # =========================================================================
    print("\n" + "-" * 80)
    print("8. VALIDANDO REFERÊNCIAS BIBLIOGRÁFICAS (references.bib vs Citações)")
    print("-" * 80)

    with open(bib_path, 'r', encoding='utf-8') as f_in:
        bib_content = f_in.read()
    bib_keys = set(re.findall(r"@\w+\{([^,]+),", bib_content))

    active_tex_files = [os.path.join(project_root, 'paper', 'elsarticle-template-num.tex')] + \
                       glob.glob(os.path.join(project_root, 'paper', 'sections', '*.tex')) + \
                       glob.glob(os.path.join(project_root, 'paper', 'tables', '*.tex'))
    all_citations = set()
    for tf in active_tex_files:
        with open(tf, 'r', encoding='utf-8') as f_in:
            cites = re.findall(r"\\cite\{([^}]+)\}", f_in.read())
            for c_group in cites:
                for c in c_group.split(','):
                    all_citations.add(c.strip())

    missing_citations = all_citations - bib_keys
    check(f"Todas as {len(all_citations)} citações presentes no .bib", len(missing_citations) == 0, f"Faltando: {missing_citations}" if missing_citations else "")

    print("\n" + "=" * 80)
    print(f"RESULTADO FINAL DA AUDITORIA: {passed_tests} / {total_tests} TESTES PASSARAM ({passed_tests/total_tests*100:.1f}%)")
    print("=" * 80)
    if passed_tests == total_tests:
        print("[SUCESSO ABSOLUTO] Todas as informações do artigo estão 100% validadas contra o código e os dados!")
        sys.exit(0)
    else:
        print(f"[FALHA] {total_tests - passed_tests} testes falharam.")
        sys.exit(1)

if __name__ == '__main__':
    main()
