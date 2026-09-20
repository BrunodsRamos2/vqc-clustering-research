import numpy as np
import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt

def calculate_summary_statistics(arr):
    """
    Retorna média, desvio padrão, erro padrão da média (SEM) e intervalo de confiança a 95%.
    """
    arr = np.asarray(arr)
    mean = np.mean(arr)
    std = np.std(arr, ddof=1) if len(arr) > 1 else 0.0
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
    """
    Executa teste de normalidade de Shapiro-Wilk nas diferenças.
    Se normais -> Paired t-test (Student).
    Se não-normais -> Wilcoxon Signed-Rank test.
    Retorna estatística, p-valor, nome do teste e estrela de significância.
    """
    diff = np.array(scores_a) - np.array(scores_b)
    if len(diff) < 3 or np.all(diff == 0):
        return {'test': 'Identical', 'stat': 0.0, 'pvalue': 1.0, 'signif': 'ns'}
        
    _, shapiro_p = stats.shapiro(diff)
    
    if shapiro_p > 0.05:
        test_name = "Paired t-test"
        stat, pval = stats.ttest_rel(scores_a, scores_b)
    else:
        test_name = "Wilcoxon signed-rank"
        try:
            stat, pval = stats.wilcoxon(scores_a, scores_b)
        except ValueError:
            stat, pval = 0.0, 1.0
            
    if pval < 0.001:
        signif = '***'
    elif pval < 0.01:
        signif = '**'
    elif pval < 0.05:
        signif = '*'
    else:
        signif = 'ns'
        
    return {
        'test': test_name,
        'stat': float(stat),
        'pvalue': float(pval),
        'signif': signif
    }

MODEL_ABBR = {
    'kernel_kmeans': 'Kernel-KM',
    'spectral_knn': 'Spec-KNN',
    'spectral_rbf': 'Spec-RBF',
    'dbscan': 'DBSCAN',
    'ukml_classical': 'UKML-Class',
    'quantum_euclidean': 'VQC-Euc',
    'uqvl_ka_geodesic': 'UQVL-KA'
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
    ax.set_title("Desempenho Médio ± Desvio Padrão (Melhores Gammas)", fontweight='bold')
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
    gammas = sorted(df_ds['gamma'].unique())
    
    fig, ax = plt.subplots(figsize=(8, 5))
    palette = {'ukml_classical': '#e67e22', 'quantum_euclidean': '#e74c3c', 'uqvl_ka_geodesic': '#2ecc71'}
    labels_map = {'ukml_classical': 'UKML Clássico (Zhuang)', 'quantum_euclidean': 'UKML Quântico Euclidiano', 'uqvl_ka_geodesic': 'UQVL-KA Quântico Geodésico'}
    
    for m in models:
        df_m = df_ds[df_ds['model'] == m]
        means = []
        stds = []
        for g in gammas:
            vals = df_m[df_m['gamma'] == g][metric].values
            means.append(np.mean(vals) if len(vals) > 0 else 0.0)
            stds.append(np.std(vals) if len(vals) > 0 else 0.0)
            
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
from sklearn.metrics import confusion_matrix

def align_labels_to_ground_truth(y_true, y_pred):
    """
    Alinha os IDs numéricos dos rótulos preditos aos rótulos do Ground Truth usando o Algoritmo Húngaro.
    Isso evita inversão de cores em agrupamentos não-supervisionados perfeitos (ex: ARI = 1.0).
    """
    cm = confusion_matrix(y_true, y_pred)
    if cm.shape[0] == cm.shape[1]:
        row_ind, col_ind = linear_sum_assignment(-cm)
        mapping = {col: row for row, col in zip(row_ind, col_ind)}
        return np.array([mapping.get(val, val) for val in y_pred])
    return y_pred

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

def plot_convergence_curves(history_dict, dataset_name, save_path=None):
    """
    Gera um gráfico lado a lado mostrando a Curva de Decaimento da Perda Total (J_total) 
    e a Evolução do ARI ao longo das épocas de treinamento para cada modelo.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    palette = {'ukml_classical': '#e67e22', 'quantum_euclidean': '#e74c3c', 'uqvl_ka_geodesic': '#2ecc71'}
    labels_map = {'ukml_classical': 'UKML Clássico (Zhuang)', 'quantum_euclidean': 'UKML Quântico Euclidiano', 'uqvl_ka_geodesic': 'UQVL-KA Quântico Geodésico'}
    
    for m_name, hist in history_dict.items():
        color = palette.get(m_name, 'blue')
        label = labels_map.get(m_name, m_name)
        
        # Plot 1: Perda Total vs Épocas
        if 'loss' in hist and 'epochs' in hist:
            ax1.plot(hist['epochs'], hist['loss'], linewidth=2, label=label, color=color)
            
        # Plot 2: ARI vs Épocas
        if 'ari' in hist and len(hist['ari']) > 0:
            ep_ari = np.linspace(1, len(hist['loss']), len(hist['ari']))
            ax2.plot(ep_ari, hist['ari'], marker='o', linewidth=2, label=label, color=color)
            
    ax1.set_xlabel("Épocas de Treinamento", fontweight='bold')
    ax1.set_ylabel("Perda Total $J_{total}$")
    ax1.set_title(f"Decaimento da Perda — {dataset_name.upper()}", fontweight='bold')
    ax1.grid(True, linestyle='--', alpha=0.5)
    ax1.legend(loc='best')
    
    ax2.set_xlabel("Épocas de Treinamento", fontweight='bold')
    ax2.set_ylabel("ARI (Adjusted Rand Index)")
    ax2.set_title(f"Evolução da Topologia (ARI) — {dataset_name.upper()}", fontweight='bold')
    ax2.grid(True, linestyle='--', alpha=0.5)
    ax2.legend(loc='best')
    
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
    q_table_005 = {2: 1.960, 3: 2.343, 4: 2.569, 5: 2.728, 6: 2.850, 7: 2.949, 8: 3.031, 9: 3.102, 10: 3.164}
    q_alpha = q_table_005.get(K, 2.728)
    cd_val = q_alpha * np.sqrt((K * (K + 1)) / (6.0 * N))
    return cd_val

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
    sp.critical_difference_diagram(mean_ranks, p_matrix, ax=ax)
    ax.set_title(title, fontweight='bold', fontsize=12)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    return fig, cd_val


