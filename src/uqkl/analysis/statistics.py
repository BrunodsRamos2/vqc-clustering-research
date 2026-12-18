import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt

def calculate_summary_statistics(arr):
    """
    Retorna média, desvio padrão, erro padrão da média (SEM) e intervalo de confiança a 95%.
    """
    arr = np.asarray(arr, dtype=float)
    arr = arr[np.isfinite(arr)]
    if len(arr) == 0:
        return {key: np.nan for key in ('mean', 'std', 'sem', 'ci95_low', 'ci95_high')}
    mean = np.mean(arr)
    std = np.std(arr, ddof=1) if len(arr) > 1 else np.nan
    sem = std / np.sqrt(len(arr)) if len(arr) > 0 else 0.0
    ci95 = 1.96 * sem
    return {
        'mean': mean,
        'std': std,
        'sem': sem,
        'ci95_low': mean - ci95,
        'ci95_high': mean + ci95
    }

def perform_hypothesis_test(scores_a, scores_b):
    """Two-sided paired Wilcoxon; caller aligns observations and applies Holm."""
    a, b = np.asarray(scores_a, dtype=float), np.asarray(scores_b, dtype=float)
    if a.ndim != 1 or a.shape != b.shape:
        raise ValueError("Paired scores must be 1D with identical shapes")
    if not np.isfinite(a).all() or not np.isfinite(b).all() or len(a) < 3:
        return {'test': 'Insufficient data', 'stat': np.nan, 'pvalue': np.nan, 'signif': 'NA'}
    diff = a - b
    if np.all(diff == 0):
        return {'test': 'Identical', 'stat': 0., 'pvalue': 1., 'signif': 'ns'}
    stat, pval = stats.wilcoxon(diff, alternative='two-sided', method='auto')
    signif = '***' if pval < .001 else '**' if pval < .01 else '*' if pval < .05 else 'ns'
    return {'test': 'Wilcoxon signed-rank', 'stat': float(stat), 'pvalue': float(pval), 'signif': signif}


MODEL_ABBR = {
    'kernel_kmeans': 'Kernel-KM',
    'spectral_knn': 'Spec-KNN',
    'spectral_rbf': 'Spec-RBF',
    'spectral_geo': 'Spec-Geo',
    'ukml_classical': 'UMKL',
    'quantum_euclidean': 'UQKL-Euc',
    'uqvl_ka_geodesic': 'UQKL-Geo'
}

def plot_statistical_boxplots(df_runs, metrics=['ari', 'nmi', 'silhouette'], save_path=None):
    """
    Gera boxplots comparativos para a distribuição das métricas entre os modelos com abreviações nos rótulos.
    """
    models = df_runs['model'].unique()
    clean_labels = [MODEL_ABBR.get(m, m) for m in models]
    n_metrics = len(metrics)
    
    fig, axes = plt.subplots(1, n_metrics, figsize=(4.5 * n_metrics, 5))
    if n_metrics == 1:
        axes = [axes]
        
    palette = ['#e67e22', '#f39c12', '#9b59b6', '#1abc9c', '#3498db', '#e74c3c', '#2ecc71']
    
    for idx, metric in enumerate(metrics):
        ax = axes[idx]
        data_to_plot = [df_runs[df_runs['model'] == m][metric].values for m in models]
        
        bp = ax.boxplot(data_to_plot, tick_labels=clean_labels, patch_artist=True,
                        boxprops=dict(facecolor='#2c3e50', color='white'),
                        capprops=dict(color='white'),
                        whiskerprops=dict(color='white'),
                        flierprops=dict(marker='o', color='red', alpha=0.5),
                        medianprops=dict(color='#f1c40f', linewidth=2))
        
        for p_idx, patch in enumerate(bp['boxes']):
            patch.set_facecolor(palette[p_idx % len(palette)])
            patch.set_alpha(0.75)
            
        ax.set_title(f"Distribuição de {metric.upper()} (N={len(data_to_plot[0])})", fontweight='bold')
        ax.set_ylabel(metric.upper())
        ax.tick_params(axis='x', rotation=15, labelsize=9)
        ax.grid(True, linestyle='--', alpha=0.5)
        
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300)
    plt.close()
    return fig

def plot_statistical_barplots(df_summary, metrics=['ari', 'nmi', 'silhouette'], save_path=None):
    """
    Gera gráficos de barra com desvio padrão (Error Bars) e abreviações curtas nos eixos X.
    """
    models = df_summary['model'].unique()
    clean_labels = [MODEL_ABBR.get(m, m) for m in models]
    x = np.arange(len(models))
    width = 0.25
    
    fig, ax = plt.subplots(figsize=(8.5, 5))
    
    for i, metric in enumerate(metrics):
        means = [df_summary[(df_summary['model'] == m) & (df_summary['metric'] == metric)]['mean'].values[0] for m in models]
        stds = [df_summary[(df_summary['model'] == m) & (df_summary['metric'] == metric)]['std'].values[0] for m in models]
        
        offset = x + (i - 1) * width
        ax.bar(offset, means, width, yerr=stds, label=metric.upper(), capsize=4, alpha=0.85)
        
    ax.set_xlabel("Modelo / Algoritmo", fontweight='bold')
    ax.set_ylabel("Score Médio")
    ax.set_title("Desempenho Médio ± Desvio Padrão", fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(clean_labels, rotation=15, fontsize=9)
    ax.legend(loc='best')
    ax.grid(True, linestyle='--', alpha=0.5)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300)
    plt.close()
    return fig

def plot_gamma_sensitivity(df_raw, dataset_name, metric='ari', save_path=None):
    """
    Plota a curva de sensibilidade ao hiperparâmetro gamma (eixo X: gamma em escala log, eixo Y: metric média ± std).
    """
    df_ds = df_raw[df_raw['dataset'] == dataset_name]
    if 'gamma' not in df_ds.columns:
        return None
        
    models = [m for m in df_ds['model'].unique() if m in ['ukml_classical', 'quantum_euclidean', 'uqvl_ka_geodesic']]
    gammas = sorted(df_ds[df_ds['model'].isin(models)]['gamma'].dropna().unique())
    
    fig, ax = plt.subplots(figsize=(8, 5))
    palette = {'ukml_classical': '#e67e22', 'quantum_euclidean': '#e74c3c', 'uqvl_ka_geodesic': '#2ecc71'}
    labels_map = {'ukml_classical': 'UKML Clássico (Zhuang)', 'quantum_euclidean': 'UKML Quântico Euclidiano', 'uqvl_ka_geodesic': 'UQVL-KA Quântico Geodésico'}
    
    for m in models:
        df_m = df_ds[df_ds['model'] == m]
        means = []
        stds = []
        for g in gammas:
            vals = df_m[df_m['gamma'] == g][metric].values
            means.append(np.mean(vals) if len(vals) > 0 else np.nan)
            stds.append(np.std(vals) if len(vals) > 0 else np.nan)
            
        means = np.array(means)
        stds = np.array(stds)
        
        ax.plot(gammas, means, marker='o', linewidth=2, label=labels_map.get(m, m), color=palette.get(m, 'blue'))
        ax.fill_between(gammas, means - stds, means + stds, color=palette.get(m, 'blue'), alpha=0.15)
        
    ax.set_xscale('log')
    ax.set_xlabel(r"Fator de Penalidade $\gamma$ (Escala Logarítmica)")
    ax.set_ylabel(metric.upper())
    ax.set_title(f"Sensibilidade ao Hiperparâmetro $\\gamma$ — Dataset: {dataset_name.upper()}")
    ax.grid(True, which="both", linestyle='--', alpha=0.5)
    ax.legend(loc='best')
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300)
    plt.close()
    return fig

from scipy.optimize import linear_sum_assignment
from sklearn.metrics import adjusted_rand_score
from sklearn.metrics.cluster import contingency_matrix

def align_labels_to_ground_truth(y_true, y_pred):
    """
    Alinha os IDs numéricos dos rótulos preditos aos rótulos do Ground Truth usando o Algoritmo Húngaro.
    Isso evita inversão de cores em agrupamentos não-supervisionados perfeitos (ex: ARI = 1.0).
    """
    true_values = np.unique(y_true)
    predicted_values = np.unique(y_pred)
    cm = contingency_matrix(y_true, y_pred)
    row_ind, col_ind = linear_sum_assignment(-cm)
    mapping = {predicted_values[col]: true_values[row] for row, col in zip(row_ind, col_ind)}
    return np.array([mapping.get(value, value) for value in y_pred])


def plot_clustering_comparison(X_np, y_true, predictions_dict, dataset_name, save_path=None):
    """
    Gera um painel comparativo 2D ou 3D mostrando o Ground Truth vs predições de cada modelo (com cores alinhadas).
    """
    n_models = len(predictions_dict) + 1  # +1 for Ground Truth
    cols = min(3, n_models)
    rows = (n_models + cols - 1) // cols
    
    is_3d = (X_np.shape[1] == 3)
    
    fig = plt.figure(figsize=(5.5 * cols, 5 * rows))
    
    # 1. Ground Truth
    if is_3d:
        ax0 = fig.add_subplot(rows, cols, 1, projection='3d')
        ax0.scatter(X_np[:, 0], X_np[:, 1], X_np[:, 2], c=y_true, cmap='Set1', edgecolors='white', s=40, alpha=0.9)
    else:
        ax0 = fig.add_subplot(rows, cols, 1)
        ax0.scatter(X_np[:, 0], X_np[:, 1], c=y_true, cmap='Set1', edgecolors='white', s=40, alpha=0.9)
        
    ax0.set_title(f"Ground Truth — {dataset_name.upper()}", fontweight='bold')
    ax0.grid(True, linestyle='--', alpha=0.3)
    
    # 2. Predições dos Modelos (com alinhamento de cores ao Ground Truth)
    for idx, (m_name, pred_info) in enumerate(predictions_dict.items(), start=2):
        if isinstance(pred_info, tuple):
            y_pred, ari_val = pred_info
        else:
            y_pred = pred_info
            ari_val = adjusted_rand_score(y_true, y_pred)
            
        y_aligned = align_labels_to_ground_truth(y_true, y_pred)
        
        if is_3d:
            ax = fig.add_subplot(rows, cols, idx, projection='3d')
            ax.scatter(X_np[:, 0], X_np[:, 1], X_np[:, 2], c=y_aligned, cmap='Set1', edgecolors='white', s=40, alpha=0.9)
        else:
            ax = fig.add_subplot(rows, cols, idx)
            ax.scatter(X_np[:, 0], X_np[:, 1], c=y_aligned, cmap='Set1', edgecolors='white', s=40, alpha=0.9)
            
        ax.set_title(f"{m_name.upper()}\nARI: {ari_val:.3f}", fontweight='bold')
        ax.grid(True, linestyle='--', alpha=0.3)
        
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300)
    plt.close()
    return fig

def calculate_critical_difference(N, K, alpha=0.05):
    """
    Calcula a Diferença Crítica (CD) do Teste de Nemenyi (Demšar, 2006).
    CD = q_alpha * sqrt( K*(K+1) / (6*N) )
    """
    if N < 1 or K < 2 or not 0 < alpha < 1:
        raise ValueError("Require N >= 1, K >= 2 and 0 < alpha < 1")
    q_alpha = stats.studentized_range.ppf(1 - alpha, K, np.inf) / np.sqrt(2)
    return float(q_alpha * np.sqrt(K * (K + 1) / (6 * N)))


def plot_nemenyi_cd_diagram(mean_ranks, p_matrix, N=16, alpha=0.05, title=None, save_path=None):
    """
    Gera e salva o Diagrama de Diferença Crítica (CD Diagram) de Nemenyi (Demšar, 2006)
    conectando grupos de modelos cujas diferenças de rank não são estatisticamente significativas.
    """
    import scikit_posthocs as sp
    K = len(mean_ranks)
    cd_val = calculate_critical_difference(N, K, alpha=alpha)
    
    if title is None:
        title = f"Diagrama de Diferença Crítica (CD Diagram) — Demšar (2006)\nCD = {cd_val:.4f} (N={N} Datasets, K={K} Modelos, α={alpha})"
        
    fig, ax = plt.subplots(figsize=(10, 4.5))
    sp.critical_difference_diagram(mean_ranks, p_matrix, ax=ax, sig_level=alpha)
    ax.set_title(title, fontweight='bold', fontsize=12)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    return fig, cd_val


