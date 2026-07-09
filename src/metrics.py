import numpy as np
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score

def evaluate_metrics(X_np, labels_pred):
    metrics = {}
    
    # Check if there's more than 1 cluster, otherwise some metrics fail
    n_unique_labels = len(np.unique(labels_pred))
    
    if 1 < n_unique_labels < len(X_np):
        metrics['silhouette'] = float(silhouette_score(X_np, labels_pred))
        metrics['davies_bouldin'] = float(davies_bouldin_score(X_np, labels_pred))
        metrics['calinski_harabasz'] = float(calinski_harabasz_score(X_np, labels_pred))
    else:
        metrics['silhouette'] = -1.0
        metrics['davies_bouldin'] = -1.0
        metrics['calinski_harabasz'] = -1.0
        
    return metrics
