import torch
from src.uqkl.quantum.kernel import generate_kernel_matrix

def uqkl_cost(weights, X_data, M_data, D_data, gamma, kernel_qnode, M_scaled=None, X1_sub=None, X2_sub=None, triu_indices=None, cost_mode="full"):
    # 1. Gera a matriz de kernel quântico: K_{\theta}
    K_theta = generate_kernel_matrix(X_data, weights, kernel_qnode, X1_sub=X1_sub, X2_sub=X2_sub, triu_indices=triu_indices)
    
    # 2. Aplica a máscara local (vizinhos mais próximos): \tilde{K}_{ij} = K_{ij} * D_{ij}
    K_masked = K_theta * D_data
    # 3. Soma das linhas para normalização: D_i = \sum_j \tilde{K}_{ij}
    row_sums = torch.sum(K_masked, dim=1, keepdim=True) + 1e-8
    # 4. Normaliza a matriz de afinidade (Matriz de Transição estocástica): K^{norm}_{ij} = \frac{\tilde{K}_{ij}}{D_i}
    K_norm = K_masked / row_sums
    
    K_norm = K_norm.to(X_data.dtype)
    
    # 5. Cálculo do Erro de Reconstrução Local (Local Reconstruction Loss):
    # R_i = x_i - \sum_j K^{norm}_{ij} x_j
    R = X_data - torch.matmul(K_norm, X_data)
    # J_{rec}(\theta) = \frac{1}{N} \sum_{i=1}^{N} \| R_i \|_2^2
    reconstruction_error = torch.mean(torch.sum(R**2, dim=1))
    
    # 6. Escalonamento da Matriz de Distância Geodésica: M^{scaled}_{ij} = \frac{M_{ij}}{\max(M)}
    if M_scaled is None:
        M_scaled = M_data / (torch.max(M_data) + 1e-8)
        
    # 7. Perda de Distorção Global Geodésica (Global Distortion Loss):
    # J_{dist}(\theta) = \gamma * \frac{1}{N^2} \sum_{i,j} K_{ij} * M^{scaled}_{ij}
    distortion = gamma * torch.mean(K_theta * M_scaled)
    
    # Retorna o Custo Total: J_{total}(\theta) = J_{rec}(\theta) + J_{dist}(\theta)
    objectives = {"full": reconstruction_error + distortion,
                  "rec_only": reconstruction_error, "dist_only": distortion}
    if cost_mode not in objectives:
        raise ValueError(f"Unknown cost mode: {cost_mode}")
    return objectives[cost_mode], reconstruction_error, distortion, K_theta
