import numpy as np
from sklearn.metrics import (
    silhouette_score, 
    davies_bouldin_score, 
    calinski_harabasz_score,
    adjusted_rand_score,
    normalized_mutual_info_score
)

def evaluate_metrics(X_np, labels_pred, y_true=None):
    """
    Avalia métricas externas baseadas na verdade do terreno (ARI, NMI)
    e métricas de qualidade de agrupamento interno (Silhueta, Davies-Bouldin, Calinski-Harabasz).
    """
    metrics = {}
    
    # 1. Métricas Externas (Ground-Truth)
    if y_true is not None:
        # Adjusted Rand Index (ARI):
        # ARI = \frac{RI - E[RI]}{\max(RI) - E[RI]}
        # Onde RI (Rand Index) é a fração de pares classificados corretamente (ambos no mesmo cluster ou em clusters diferentes).
        # Varia de -1.0 a 1.0 (onde 1.0 é o agrupamento perfeito, e 0.0 é equivalente a escolha aleatória).
        metrics['ari'] = float(adjusted_rand_score(y_true, labels_pred))
        
        # Normalized Mutual Information (NMI):
        # NMI(Y, \hat{Y}) = \frac{2 * I(Y; \hat{Y})}{H(Y) + H(\hat{Y})}
        # Onde I(Y; \hat{Y}) é a informação mútua entre as classes e H(Y) é a entropia das partições.
        # Varia de 0.0 a 1.0 (onde 1.0 indica que as classes preditas determinam perfeitamente as reais).
        metrics['nmi'] = float(normalized_mutual_info_score(y_true, labels_pred))
        
    # 2. Métricas Internas (Qualidade do Espaço de Agrupamento)
    n_unique_labels = len(np.unique(labels_pred))
    # As métricas internas exigem que tenhamos mais de 1 cluster e menos do que o número total de amostras
    if 1 < n_unique_labels < len(X_np):
        # Silhouette Score:
        # s_i = \frac{b_i - a_i}{\max(a_i, b_i)}
        # Onde a_i é a distância média intra-classe de x_i, e b_i é a distância média inter-classe mais próxima de x_i.
        # Varia de -1.0 a 1.0 (valores altos indicam que os pontos estão bem aninhados e separados).
        metrics['silhouette'] = float(silhouette_score(X_np, labels_pred))
        
        # Davies-Bouldin Index (DB):
        # DB = \frac{1}{k} \sum_{i=1}^{k} \max_{j \neq i} \left( \frac{s_i + s_j}{d(c_i, c_j)} \right)
        # Onde s_i é a dispersão interna do cluster i, e d(c_i, c_j) é a distância entre os centroides.
        # Valores menores indicam agrupamentos mais densos e melhor separados (idealmente mais próximos de 0).
        metrics['davies_bouldin'] = float(davies_bouldin_score(X_np, labels_pred))
        
        # Calinski-Harabasz Index (CH - Critério da Razão de Variância):
        # CH = \frac{Tr(B_k)}{Tr(W_k)} * \frac{N - k}{k - 1}
        # Onde B_k é a matriz de dispersão entre-clusters (between-group) e W_k é a dispersão intra-cluster (within-group).
        # Valores maiores indicam clusters mais compactos e bem distribuídos espacialmente.
        metrics['calinski_harabasz'] = float(calinski_harabasz_score(X_np, labels_pred))
    else:
        metrics['silhouette'] = float('nan')
        metrics['davies_bouldin'] = float('nan')
        metrics['calinski_harabasz'] = float('nan')
        metrics['internal_metrics_reason'] = 'requires_between_2_and_N_minus_1_clusters'

    return metrics
