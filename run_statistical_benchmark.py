#!/usr/bin/env python
import argparse
import os
import time
import numpy as np
import pandas as pd
import torch

from src.config_loader import ExperimentConfig, get_dataset_specs, get_global_defaults
from src.data_loader import load_data
from src.distances import compute_distance_matrices
from src.model import setup_quantum_model, train_model
from src.ukml_classical import train_classical_ukml
from src.metrics import evaluate_metrics
from src.statistical_analysis import (
    calculate_summary_statistics,
    perform_hypothesis_test,
    plot_statistical_boxplots,
    plot_statistical_barplots,
    plot_gamma_sensitivity,
    plot_clustering_comparison,
    plot_convergence_curves
)
from sklearn.cluster import SpectralClustering, KMeans, DBSCAN
from sklearn.metrics.pairwise import rbf_kernel
from sklearn.neighbors import NearestNeighbors
from scipy.spatial.distance import pdist

def compute_median_gamma(X_np):
    """Calcula gamma = 1 / (2 * sigma^2) usando a Heurística da Mediana."""
    dists = pdist(X_np, metric='euclidean')
    median_dist = float(np.median(dists))
    if median_dist <= 1e-7:
        return 1.0
    sigma = median_dist
    return float(1.0 / (2.0 * (sigma ** 2)))

def estimate_dbscan_eps(X_np, k=5):
    """Estima o eps do DBSCAN pelo método do cotovelo (Knee/Elbow) na curva de distâncias ao k-ésimo vizinho."""
    nbrs = NearestNeighbors(n_neighbors=k).fit(X_np)
    distances, _ = nbrs.kneighbors(X_np)
    k_distances = np.sort(distances[:, -1])
    n = len(k_distances)
    p1 = np.array([0.0, k_distances[0]])
    p2 = np.array([float(n - 1), k_distances[-1]])
    
    line_vec = p2 - p1
    line_len = np.linalg.norm(line_vec)
    if line_len <= 1e-7:
        return 0.35
    line_unitvec = line_vec / line_len
    
    points = np.column_stack([np.arange(n, dtype=float), k_distances])
    vec_from_p1 = points - p1
    scalar_proj = np.dot(vec_from_p1, line_unitvec)
    proj_vec = np.outer(scalar_proj, line_unitvec)
    dist_to_line = np.linalg.norm(vec_from_p1 - proj_vec, axis=1)
    
    knee_idx = int(np.argmax(dist_to_line))
    knee_eps = float(k_distances[knee_idx])
    return max(knee_eps, 0.05)

def run_quantum_model_instance(config, X_np, y_true, device, distance_metric='geodesic', gamma=1.0, model_name="VQC", verbose=False):
    config.distance_metric = distance_metric
    config.gamma = gamma
    X_tensor = torch.tensor(X_np, device=device, dtype=torch.float32)
    M_np, D_np, M_tensor, D_tensor = compute_distance_matrices(X_np, config, device)
    
    kernel_qnode = setup_quantum_model(config)
    weights, history, K_tensor = train_model(
        config, X_tensor, M_tensor, D_tensor, kernel_qnode, device,
        model_name=model_name, verbose=verbose
    )
    K_opt = K_tensor.cpu().numpy()
    
    sc = SpectralClustering(n_clusters=config.n_clusters, affinity='precomputed', random_state=config.seed)
    labels_pred = sc.fit_predict(K_opt)
    
    metrics = evaluate_metrics(X_np, labels_pred, y_true=y_true)
    final_gamma = history['gamma'][-1] if 'gamma' in history and len(history['gamma']) > 0 else gamma
    metrics['final_gamma'] = final_gamma
    metrics['stopped_epoch'] = len(history.get('loss', []))
    metrics['max_epochs'] = config.epochs
    return metrics, K_opt, labels_pred

def main(cli_args=None):
    json_defaults = get_global_defaults()
    parser = argparse.ArgumentParser(description="Pipeline de Benchmark Estatístico e Sensibilidade a Gamma")
    parser.add_argument("--n-runs", type=int, default=json_defaults.get("n_runs", 10), help="Número de execuções independentes")
    parser.add_argument("--n-samples", type=int, default=json_defaults.get("n_samples", 200), help="Número de pontos por dataset")
    parser.add_argument("--gammas", nargs="+", type=float, default=json_defaults.get("gammas", [10.0]), help="Grade de gammas (padrão não-supervisionado: 10.0)")
    parser.add_argument("--patience", type=int, default=json_defaults.get("patience", 10), help="Paciência do Early Stopping")
    parser.add_argument("--min-delta", type=float, default=json_defaults.get("min_delta", 0.0001), help="Melhoria mínima da perda para o Early Stopping")
    parser.add_argument("--disable-early-stopping", action="store_true", default=False, help="Desativa o Early Stopping")
    parser.add_argument("--datasets", nargs="+", default=list(get_dataset_specs().keys()), help="Lista de datasets")
    parser.add_argument("--epochs", type=int, default=json_defaults.get("epochs", 100), help="Número de épocas de treinamento por modelo")
    parser.add_argument("--layers", type=int, default=json_defaults.get("layers", 10), help="Número de camadas (L) do circuito VQC")
    parser.add_argument("--models", nargs="+", default=["all"], help="Lista de modelos para rodar: kernel_kmeans, spectral_knn, spectral_rbf, dbscan, ukml_classical, quantum_euclidean, uqvl_ka_geodesic, ou 'all'")
    parser.add_argument("--verbose-quantum", action="store_true", default=json_defaults.get("verbose_quantum", False), help="Mostra progresso interno de épocas do VQC")
    parser.add_argument("--output-dir", type=str, default=json_defaults.get("output_dir", "results/statistical_benchmark"), help="Diretório de saída")
    args = parser.parse_args(cli_args)
    
    os.makedirs(args.output_dir, exist_ok=True)
    plots_dir = os.path.join(args.output_dir, "plots")
    kernels_dir = os.path.join(args.output_dir, "kernels")
    raw_data_dir = os.path.join(args.output_dir, "raw_data")
    reports_dir = os.path.join(args.output_dir, "reports")
    os.makedirs(plots_dir, exist_ok=True)
    os.makedirs(kernels_dir, exist_ok=True)
    os.makedirs(raw_data_dir, exist_ok=True)
    os.makedirs(reports_dir, exist_ok=True)
    
    device = torch.device("cpu")
    raw_results = []
    
    total_ds = len(args.datasets)
    gamma_mode_str = f"Gammas: {args.gammas}"
    print("=" * 80)
    print(f"  BENCHMARK ESTATÍSTICO DE CLUSTERING (N = {args.n_runs} Rodadas por Modelo)")
    print(f"  Datasets ({total_ds}): {', '.join(args.datasets)}")
    print(f"  Camadas VQC: L={args.layers} | Épocas VQC: {args.epochs} | {gamma_mode_str}")
    print("=" * 80)
    
    for ds_idx, dataset in enumerate(args.datasets, start=1):
        print(f"\n[DATASET {ds_idx}/{total_ds}: {dataset.upper()}]")
        best_ari_rep = {}     # Guarda maior ARI por modelo
        predictions_rep = {}  # Guarda (predições, ari) da melhor rodada por modelo para gráfico 2D/3D
        kernels_rep = {}      # Guarda matriz K_opt da melhor rodada por modelo para .npz
        
        # Estruturas para acumular matrizes K_opt de TODAS as N rodadas
        all_kernels_c = []
        all_kernels_qe = []
        all_kernels_qg = []

        def check_update_rep(model_display_name, labels, K_matrix, ari_val):
            if run_idx == 0:
                if model_display_name not in best_ari_rep or ari_val >= best_ari_rep.get(model_display_name, -1.0):
                    best_ari_rep[model_display_name] = ari_val
                    predictions_rep[model_display_name] = (labels, ari_val)
                    if K_matrix is not None:
                        kernels_rep[model_display_name] = K_matrix
        
        should_run = lambda m: ('all' in args.models) or (m in args.models)

        for run_idx in range(args.n_runs):
            seed = 42 + run_idx
            print(f"\n  ---> Rodada [{run_idx + 1:02d}/{args.n_runs:02d}] (Seed: {seed})")
            
            config = ExperimentConfig.for_dataset(
                dataset,
                n_samples=args.n_samples,
                epochs=args.epochs,
                layers=args.layers,
                patience=args.patience,
                min_delta=args.min_delta,
                use_early_stopping=not args.disable_early_stopping,
                seed=seed
            )
            
            X_np, y_true, _ = load_data(config)
            
            # 1. Kernel K-Means (RBF Kernel com Heurística da Mediana)
            if should_run('kernel_kmeans'):
                t0 = time.time()
                g_med = compute_median_gamma(X_np)
                K_rbf = rbf_kernel(X_np, gamma=g_med)
                kkm = KMeans(n_clusters=config.n_clusters, random_state=seed, n_init=10)
                labels_kkm = kkm.fit_predict(K_rbf)
                m_kkm = evaluate_metrics(X_np, labels_kkm, y_true=y_true)
                dt = time.time() - t0
                m_kkm.update({'time': dt, 'model': 'kernel_kmeans', 'dataset': dataset, 'run': run_idx, 'seed': seed, 'gamma': g_med, 'final_gamma': g_med})
                raw_results.append(m_kkm)
                print(f"      - Kernel KMeans (gamma_med={g_med:6.4f}) | ARI: {m_kkm['ari']:.4f} | NMI: {m_kkm['nmi']:.4f} | ({dt:.2f}s)")
                check_update_rep('Kernel KMeans', labels_kkm, K_rbf, m_kkm['ari'])
            
            # 2. Spectral Clustering KNN Clássico (k fixado em b_neighbors para equivalência estrutural com UQVL-KA)
            if should_run('spectral_knn'):
                t0 = time.time()
                k_val = config.b_neighbors
                sc_knn = SpectralClustering(
                    n_clusters=config.n_clusters,
                    affinity='nearest_neighbors',
                    n_neighbors=k_val,
                    random_state=seed
                )
                labels_knn = sc_knn.fit_predict(X_np)
                m_knn = evaluate_metrics(X_np, labels_knn, y_true=y_true)
                dt = time.time() - t0
                m_knn.update({'time': dt, 'model': 'spectral_knn', 'dataset': dataset, 'run': run_idx, 'seed': seed, 'gamma': float(k_val), 'final_gamma': float(k_val)})
                raw_results.append(m_knn)
                print(f"      - Spectral KNN (k={k_val:2d})          | ARI: {m_knn['ari']:.4f} | NMI: {m_knn['nmi']:.4f} | ({dt:.2f}s)")
                check_update_rep('Spectral KNN', labels_knn, None, m_knn['ari'])

            # 3. Spectral Clustering RBF Clássico (Heurística da Mediana)
            if should_run('spectral_rbf'):
                t0 = time.time()
                g_med = compute_median_gamma(X_np)
                sc_rbf = SpectralClustering(
                    n_clusters=config.n_clusters,
                    affinity='rbf',
                    gamma=g_med,
                    random_state=seed
                )
                labels_rbf = sc_rbf.fit_predict(X_np)
                m_rbf = evaluate_metrics(X_np, labels_rbf, y_true=y_true)
                dt = time.time() - t0
                m_rbf.update({'time': dt, 'model': 'spectral_rbf', 'dataset': dataset, 'run': run_idx, 'seed': seed, 'gamma': g_med, 'final_gamma': g_med})
                raw_results.append(m_rbf)
                print(f"      - Spectral RBF (gamma_med={g_med:6.4f})   | ARI: {m_rbf['ari']:.4f} | NMI: {m_rbf['nmi']:.4f} | ({dt:.2f}s)")
                check_update_rep('Spectral RBF', labels_rbf, None, m_rbf['ari'])

            # 4. DBSCAN Clássico (Heurística do Cotovelo no 5-NN distance graph)
            if should_run('dbscan'):
                t0 = time.time()
                eps_knee = estimate_dbscan_eps(X_np, k=config.b_neighbors)
                db = DBSCAN(eps=eps_knee, min_samples=3)
                labels_db = db.fit_predict(X_np)
                m_db = evaluate_metrics(X_np, labels_db, y_true=y_true)
                dt = time.time() - t0
                m_db.update({'time': dt, 'model': 'dbscan', 'dataset': dataset, 'run': run_idx, 'seed': seed, 'gamma': eps_knee, 'final_gamma': eps_knee})
                raw_results.append(m_db)
                n_found = len(set(labels_db)) - (1 if -1 in labels_db else 0)
                print(f"      - DBSCAN (eps_knee={eps_knee:6.4f})      | ARI: {m_db['ari']:.4f} | NMI: {m_db['nmi']:.4f} | ({dt:.2f}s, {n_found} cl)")
                check_update_rep('DBSCAN', labels_db, None, m_db['ari'])

                # Modelos com penalidade gamma (UMKL e VQCs)
                for g in args.gammas:
                    # 5. UKML Clássico Original (Zhuang et al., 2011)
                    if should_run('ukml_classical'):
                        t0 = time.time()
                        labels_c, K_c, _, _ = train_classical_ukml(
                            X_np, n_clusters=config.n_clusters, b_neighbors=config.b_neighbors,
                            gamma_dist=g, epochs=config.epochs, seed=seed
                        )
                        m_c = evaluate_metrics(X_np, labels_c, y_true=y_true)
                        dt = time.time() - t0
                        m_c.update({'time': dt, 'model': 'ukml_classical', 'dataset': dataset, 'run': run_idx, 'seed': seed, 'gamma': g, 'final_gamma': g})
                        raw_results.append(m_c)
                        all_kernels_c.append(K_c)
                        print(f"      - UKML Clássico (g={g})    | ARI: {m_c['ari']:.4f} | NMI: {m_c['nmi']:.4f} | ({dt:.2f}s)")
                        check_update_rep('UKML Clássico', labels_c, K_c, m_c['ari'])
                    
                    # 6. UKML Quântico Euclidiano
                    if should_run('quantum_euclidean'):
                        t0 = time.time()
                        m_qe, K_qe, labels_qe = run_quantum_model_instance(
                            config, X_np, y_true, device, distance_metric='euclidean', gamma=g,
                            model_name=f"VQC Euclidiano (g={g})", verbose=args.verbose_quantum
                        )
                        dt = time.time() - t0
                        m_qe.update({'time': dt, 'model': 'quantum_euclidean', 'dataset': dataset, 'run': run_idx, 'seed': seed, 'gamma': g})
                        raw_results.append(m_qe)
                        all_kernels_qe.append(K_qe)
                        ep_qe = m_qe.get('stopped_epoch', config.epochs)
                        es_qe_str = f" [EarlyStop: época {ep_qe}/{config.epochs}]" if ep_qe < config.epochs else f" [épocas: {config.epochs}]"
                        print(f"      - UKML Quântico Euclidiano| ARI: {m_qe['ari']:.4f} | NMI: {m_qe['nmi']:.4f}{es_qe_str} | ({dt:.2f}s)")
                        check_update_rep('VQC Euclidiano', labels_qe, K_qe, m_qe['ari'])
                    
                    # 7. UQVL-KA Quântico Geodésico
                    if should_run('uqvl_ka_geodesic'):
                        t0 = time.time()
                        m_qg, K_qg, labels_qg = run_quantum_model_instance(
                            config, X_np, y_true, device, distance_metric='geodesic', gamma=g,
                            model_name=f"UQVL-KA Geodésico (g={g})", verbose=args.verbose_quantum
                        )
                        dt = time.time() - t0
                        m_qg.update({'time': dt, 'model': 'uqvl_ka_geodesic', 'dataset': dataset, 'run': run_idx, 'seed': seed, 'gamma': g})
                        raw_results.append(m_qg)
                        all_kernels_qg.append(K_qg)
                        ep_qg = m_qg.get('stopped_epoch', config.epochs)
                        es_qg_str = f" [EarlyStop: época {ep_qg}/{config.epochs}]" if ep_qg < config.epochs else f" [épocas: {config.epochs}]"
                        print(f"      - UQVL-KA Quântico Geodês. | ARI: {m_qg['ari']:.4f} | NMI: {m_qg['nmi']:.4f}{es_qg_str} | ({dt:.2f}s)")
                        check_update_rep('UQVL-KA Geodésico', labels_qg, K_qg, m_qg['ari'])

            if run_idx == 0:
                X_rep = X_np.copy()
                y_true_rep = y_true.copy()

        # Converter resultados preliminares em DataFrame
        df_raw_current = pd.DataFrame(raw_results)
        
        # 1. Salvar as Matrizes de Kernel de TODAS as N rodadas em formato comprimido NumPy .npz (se geradas)
        kernel_npz_path = os.path.join(kernels_dir, f"{dataset}_kernels.npz")
        if len(all_kernels_qg) > 0 or len(all_kernels_c) > 0 or not os.path.exists(kernel_npz_path):
            np.savez_compressed(
                kernel_npz_path,
                X_rep=X_rep,
                y_true_rep=y_true_rep,
                K_ukml_classical_rep=kernels_rep.get('UKML Clássico'),
                K_quantum_euclidean_rep=kernels_rep.get('VQC Euclidiano'),
                K_uqvl_ka_geodesic_rep=kernels_rep.get('UQVL-KA Geodésico'),
                K_ukml_classical_all=np.array(all_kernels_c),
                K_quantum_euclidean_all=np.array(all_kernels_qe),
                K_uqvl_ka_geodesic_all=np.array(all_kernels_qg)
            )
        
        # 2. Plotar Painel Comparativo 2D/3D de Clustering com as coordenadas X_rep exatas da seed 42
        if len(predictions_rep) > 0:
            cluster_plot_path = os.path.join(plots_dir, f"{dataset}_clustering_comparison.png")
            plot_clustering_comparison(X_rep, y_true_rep, predictions_rep, dataset_name=dataset, save_path=cluster_plot_path)
        
        # 3. Plotar Curva de Sensibilidade a Gamma (se houver variação de gamma)
        if 'gamma' in df_raw_current.columns and df_raw_current['gamma'].nunique() > 1:
            sens_path = os.path.join(plots_dir, f"{dataset}_gamma_sensitivity.png")
            plot_gamma_sensitivity(df_raw_current, dataset_name=dataset, metric='ari', save_path=sens_path)
        
        # 4. Plotar Boxplot do Dataset
        if len(df_raw_current) > 0 and len(df_raw_current[df_raw_current['dataset'] == dataset]) > 0:
            box_path = os.path.join(plots_dir, f"{dataset}_boxplot.png")
            plot_statistical_boxplots(df_raw_current[df_raw_current['dataset'] == dataset], metrics=['ari', 'nmi', 'silhouette'], save_path=box_path)
        
        print(f"  [✓ CONCLUÍDO DATASET {dataset.upper()}] Resultados processados para os modelos selecionados.")

    # Converter resultados finais em DataFrame e mesclar granularmente por (dataset, model)
    df_new = pd.DataFrame(raw_results)
    raw_csv_path = os.path.join(raw_data_dir, "runs_metrics_raw.csv")
    if os.path.exists(raw_csv_path):
        df_old = pd.read_csv(raw_csv_path)
        if len(df_new) > 0:
            # Filtra removendo apenas as combinações exatas de (dataset, model) que foram rodadas agora
            models_run = df_new['model'].unique()
            datasets_run = df_new['dataset'].unique()
            mask_replace = (df_old['dataset'].isin(datasets_run)) & (df_old['model'].isin(models_run))
            df_old_kept = df_old[~mask_replace]
            df_raw = pd.concat([df_old_kept, df_new], ignore_index=True)
        else:
            df_raw = df_old
    else:
        df_raw = df_new
    df_raw.to_csv(raw_csv_path, index=False)
    print(f"\nResultados brutos finais salvos/mesclados em: {raw_csv_path} (Total de registros: {len(df_raw)})")

    # Calcular Resumo Estatístico sobre TODOS os datasets presentes em df_raw
    summary_list = []
    hypothesis_list = []
    
    metrics_to_eval = ['ari', 'nmi', 'silhouette']
    all_unique_datasets = df_raw['dataset'].unique()
    
    for dataset in all_unique_datasets:
        df_ds = df_raw[df_raw['dataset'] == dataset]
        
        # Selecionar o melhor gamma de UQVL-KA Geodésico no dataset
        df_our = df_ds[df_ds['model'] == 'uqvl_ka_geodesic']
        best_g_our = df_our.groupby('gamma')['ari'].mean().idxmax() if len(df_our) > 0 else 1.0
        scores_our = df_our[df_our['gamma'] == best_g_our]
        
        for model in df_ds['model'].unique():
            df_m = df_ds[df_ds['model'] == model]
            best_g_m = df_m.groupby('gamma')['ari'].mean().idxmax() if 'gamma' in df_m.columns and len(df_m) > 0 else 1.0
            scores_m = df_m[df_m['gamma'] == best_g_m]
            
            for metric in metrics_to_eval:
                stats_res = calculate_summary_statistics(scores_m[metric].values)
                summary_list.append({
                    'dataset': dataset,
                    'model': model,
                    'best_gamma': best_g_m,
                    'metric': metric,
                    'mean': stats_res['mean'],
                    'std': stats_res['std'],
                    'sem': stats_res['sem'],
                    'ci95_low': stats_res['ci95_low'],
                    'ci95_high': stats_res['ci95_high']
                })
                
                if model != 'uqvl_ka_geodesic':
                    htest = perform_hypothesis_test(scores_our[metric].values, scores_m[metric].values)
                    hypothesis_list.append({
                        'dataset': dataset,
                        'comparison': f"uqvl_ka_geodesic (g={best_g_our}) vs {model} (g={best_g_m})",
                        'metric': metric,
                        'test_name': htest['test'],
                        'p_value': htest['pvalue'],
                        'significance': htest['signif']
                    })

    df_summary = pd.DataFrame(summary_list)
    summary_csv_path = os.path.join(reports_dir, "statistical_summary.csv")
    df_summary.to_csv(summary_csv_path, index=False)
    
    df_htest = pd.DataFrame(hypothesis_list)
    htest_csv_path = os.path.join(reports_dir, "hypothesis_tests.csv")
    df_htest.to_csv(htest_csv_path, index=False)
    
    # Gerar Gráficos por Dataset
    for dataset in all_unique_datasets:
        df_ds = df_raw[df_raw['dataset'] == dataset]
        box_path = os.path.join(plots_dir, f"{dataset}_boxplot.png")
        plot_statistical_boxplots(df_ds, metrics=metrics_to_eval, save_path=box_path)
        
        df_sum_ds = df_summary[df_summary['dataset'] == dataset]
        bar_path = os.path.join(plots_dir, f"{dataset}_barplot_std.png")
        plot_statistical_barplots(df_sum_ds, metrics=metrics_to_eval, save_path=bar_path)

    # Gerar Relatório Markdown Resumido
    report_path = os.path.join(reports_dir, "statistical_report.md")
    with open(report_path, 'w') as f:
        f.write(f"# Relatório de Validação Estatística & Grade de Gammas (N = {args.n_runs} Execuções)\n\n")
        f.write("## Tabela de Desempenho Médio ± Desvio Padrão (Melhor Configuração de Gamma por Modelo)\n\n")
        
        pivot_df = df_summary.pivot_table(
            index=['dataset', 'model', 'best_gamma'],
            columns='metric',
            values=['mean', 'std']
        )
        try:
            f.write(pivot_df.to_markdown())
            f.write("\n\n## Testes de Significância Estatística (p-valores entre as Melhores Configurações)\n\n")
            f.write(df_htest.to_markdown(index=False))
        except Exception:
            f.write(pivot_df.to_string())
            f.write("\n\n## Testes de Significância Estatística (p-valores entre as Melhores Configurações)\n\n")
            f.write(df_htest.to_string(index=False))
        
    print(f"Relatório estatístico final gerado em: {report_path}")
    print("=== Benchmark Estatístico Concluído com Sucesso! ===")

if __name__ == "__main__":
    main()
