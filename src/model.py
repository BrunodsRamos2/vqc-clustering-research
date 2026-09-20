import pennylane as qml
import torch
import numpy as np
import time

def setup_quantum_model(config):
    # Inicializa o dispositivo quântico simulado com n_qubits
    # Equação do Estado Inicial: |0⟩^{\otimes n}
    dev = qml.device("default.qubit", wires=config.n_qubits)
    use_nl = getattr(config, 'use_nonlinear_embedding', False)
    
    def quantum_embedding(weights, x):
        D_feat = x.shape[1]
        for W in weights:
            for i in range(config.n_qubits):
                feature_idx = i % D_feat
                if use_nl:
                    # Mapeamento Não-Linear (Feature Map Não-Linear)
                    f_next = (i + 1) % D_feat
                    term_linear = x[:, feature_idx]                             # x_i
                    term_sin = torch.sin(np.pi * x[:, feature_idx])             # sin(\pi * x_i)
                    term_cross = x[:, feature_idx] * x[:, f_next]               # x_i * x_{i+1}
                    
                    # Rotações parametrizadas não-lineares:
                    # \phi_{RY} = w_{i,0} * x_i + w_{i,1} * sin(\pi * x_i) + w_{i,2}
                    phi_ry = W[i, 0] * term_linear + W[i, 1] * term_sin + W[i, 2]
                    # \phi_{RZ} = w_{i,3} * (x_i * x_{i+1}) + w_{i,4} * sin(\pi * x_i)
                    phi_rz = W[i, 3] * term_cross + W[i, 4] * term_sin
                    
                    # Aplicação das portas de rotação de qubit único: U_i = R_Z(\phi_{RZ}) R_Y(\phi_{RY})
                    qml.RY(phi_ry, wires=i)
                    qml.RZ(phi_rz, wires=i)
                else:
                    # Mapeamento Linear tradicional (Feature Map Linear)
                    # \phi_{RY} = w_{i,0} * x_i + w_{i,1}
                    qml.RY(W[i, 0] * x[:, feature_idx] + W[i, 1], wires=i)
                    # \phi_{RZ} = w_{i,2} * x_i
                    qml.RZ(W[i, 2] * x[:, feature_idx], wires=i)
            
            # Emaranhamento quântico via anel de CNOTs: CNOT_{i, i+1}
            # \prod_{i=1}^{n} CNOT_{i, (i+1) \pmod n}
            if config.n_qubits > 1:
                for i in range(config.n_qubits):
                    qml.CNOT(wires=[i, (i + 1) % config.n_qubits])
                    
    @qml.qnode(dev, interface="torch", diff_method="backprop")
    def kernel_qnode(x1, x2, weights):
        # Mapeamento de estado para x1: |ψ(x1, \theta)⟩ = U(x1, \theta)|0⟩
        quantum_embedding(weights, x1)
        # Mapeamento adjunto (inverso) para x2: ⟨ψ(x2, \theta)| = ⟨0|U^\dagger(x2, \theta)
        qml.adjoint(quantum_embedding)(weights, x2)
        # Retorna a distribuição de probabilidade de estados na base computacional.
        # A probabilidade de obter o estado |0⟩^{\otimes n} corresponde à fidelidade quântica:
        # K_{\theta}(x1, x2) = |⟨ψ(x1, \theta) | ψ(x2, \theta)⟩|^2 = |⟨0| U^\dagger(x2, \theta) U(x1, \theta) |0⟩|^2
        return qml.probs(wires=range(config.n_qubits))
        
    return kernel_qnode

def generate_kernel_matrix(X_data, weights, kernel_qnode, X1_sub=None, X2_sub=None, triu_indices=None, batch_size=20000):
    N = len(X_data)
    if triu_indices is None:
        triu_indices = torch.triu_indices(N, N, offset=1, device=X_data.device)
    if X1_sub is None or X2_sub is None:
        X1_sub = X_data[triu_indices[0]]
        X2_sub = X_data[triu_indices[1]]
        
    num_pairs = len(X1_sub)
    if num_pairs <= batch_size:
        probs = kernel_qnode(X1_sub, X2_sub, weights)
        K_vals = probs[:, 0].to(X_data.dtype)
    else:
        K_vals_list = []
        for start_idx in range(0, num_pairs, batch_size):
            end_idx = min(start_idx + batch_size, num_pairs)
            x1_batch = X1_sub[start_idx:end_idx]
            x2_batch = X2_sub[start_idx:end_idx]
            probs_batch = kernel_qnode(x1_batch, x2_batch, weights)
            K_vals_list.append(probs_batch[:, 0].to(X_data.dtype))
        K_vals = torch.cat(K_vals_list, dim=0)

    # K_{ii} = 1.0 (propriedade de normalização da fidelidade)
    K_theta = torch.eye(N, dtype=X_data.dtype, device=X_data.device)
    # Preenche a matriz simétrica de kernel quântico: K_{\theta}
    K_theta[triu_indices[0], triu_indices[1]] = K_vals
    K_theta[triu_indices[1], triu_indices[0]] = K_vals
    return K_theta

def umkl_cost(weights, X_data, M_data, D_data, gamma, kernel_qnode, M_scaled=None, X1_sub=None, X2_sub=None, triu_indices=None):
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
    reconstruction_error = torch.mean(R**2)
    
    # 6. Escalonamento da Matriz de Distância Geodésica: M^{scaled}_{ij} = \frac{M_{ij}}{\max(M)}
    if M_scaled is None:
        M_scaled = M_data / (torch.max(M_data) + 1e-8)
        
    # 7. Perda de Distorção Global Geodésica (Global Distortion Loss):
    # J_{dist}(\theta) = \gamma * \frac{1}{N^2} \sum_{i,j} K_{ij} * M^{scaled}_{ij}
    distortion = gamma * torch.mean(K_theta * M_scaled)
    
    # Retorna o Custo Total: J_{total}(\theta) = J_{rec}(\theta) + J_{dist}(\theta)
    return reconstruction_error + distortion, reconstruction_error, distortion, K_theta

def train_model(config, X_tensor, M_tensor, D_tensor, kernel_qnode, device, model_name="VQC Model", verbose=False, use_dynamic_gamma=True):
    torch.manual_seed(config.seed)
    use_nl = getattr(config, 'use_nonlinear_embedding', False)
    num_params_per_qubit = 5 if use_nl else 3
    # Inicialização dos pesos θ ~ N(0, 0.01) de tamanho (layers, n_qubits, num_params)
    weights = torch.randn(config.layers, config.n_qubits, num_params_per_qubit, device=device, requires_grad=True)
    weights.data *= 0.5 
    
    opt = torch.optim.Adam([weights], lr=config.learning_rate, weight_decay=config.weight_decay)
    
    history = {'loss': [], 'rec': [], 'dist': [], 'gamma': []}
    
    start_time = time.time()
    gamma_current = config.gamma

    N = len(X_tensor)
    triu_indices = torch.triu_indices(N, N, offset=1, device=device)
    X1_sub = X_tensor[triu_indices[0]]
    X2_sub = X_tensor[triu_indices[1]]
    # M^{scaled} = M / \max(M)
    M_scaled = M_tensor / (torch.max(M_tensor) + 1e-8)
    
    use_es = getattr(config, 'use_early_stopping', True)
    patience = getattr(config, 'patience', 10)
    min_delta = getattr(config, 'min_delta', 0.0001)

    best_loss = float('inf')
    best_weights = weights.clone().detach()
    best_K_tensor = None
    patience_counter = 0
    
    if verbose:
        mode_str = "GradNorm Adaptativo" if use_dynamic_gamma else f"Fixo (gamma={config.gamma})"
        es_str = f" | Early Stopping: sim (patience={patience})" if use_es else ""
        print(f"  [Treinando {model_name} | Qubits: {config.n_qubits} | Épocas Max: {config.epochs} | Gamma: {mode_str}{es_str}]")
    
    for epoch in range(config.epochs):
        opt.zero_grad()
        
        if use_dynamic_gamma:
            # Calcular perdas brutas (com \gamma = 1.0 para isolar as magnitudes dos gradientes)
            _, rec, dist_raw, K_tensor = umkl_cost(
                weights, X_tensor, M_tensor, D_tensor, gamma=1.0, kernel_qnode=kernel_qnode,
                M_scaled=M_scaled, X1_sub=X1_sub, X2_sub=X2_sub, triu_indices=triu_indices
            )
            
            # Balanceamento GradNorm Dinâmico a cada 5 épocas:
            # \gamma_t = \frac{\| \nabla_{\theta} J_{rec} \|_2}{\| \nabla_{\theta} J_{dist} \|_2}
            if epoch % 5 == 0 or epoch == 0:
                g_rec = torch.autograd.grad(rec, weights, retain_graph=True)[0]
                g_dist = torch.autograd.grad(dist_raw, weights, retain_graph=True)[0]
                
                norm_rec = torch.norm(g_rec)
                norm_dist = torch.norm(g_dist)
                
                if norm_dist > 1e-8 and norm_rec > 1e-8:
                    gamma_t = (norm_rec / (norm_dist + 1e-8)).item()
                    gamma_current = float(np.clip(gamma_t, 1e-4, 1e2))
                else:
                    gamma_current = config.gamma
                
            # J_{total}(\theta) = J_{rec}(\theta) + \gamma_t * J_{dist}(\theta)
            loss = rec + gamma_current * dist_raw
            dist = gamma_current * dist_raw
        else:
            # J_{total}(\theta) = J_{rec}(\theta) + \gamma * J_{dist}(\theta)
            loss, rec, dist, K_tensor = umkl_cost(
                weights, X_tensor, M_tensor, D_tensor, gamma=config.gamma, kernel_qnode=kernel_qnode,
                M_scaled=M_scaled, X1_sub=X1_sub, X2_sub=X2_sub, triu_indices=triu_indices
            )
            gamma_current = config.gamma

        # Otimização por retropropagação (backpropagation):
        # \theta_{t+1} = Adam(\theta_t, \nabla_{\theta} J_{total})
        loss.backward()
        opt.step()
        
        loss_val = loss.item()
        history['loss'].append(loss_val)
        history['rec'].append(rec.item())
        history['dist'].append(dist.item())
        history['gamma'].append(gamma_current)

        # Critério de parada precoce (Early Stopping) para evitar overfitting
        if use_es:
            if best_loss - loss_val > min_delta:
                best_loss = loss_val
                best_weights = weights.clone().detach()
                best_K_tensor = K_tensor.detach().clone()
                patience_counter = 0
            else:
                patience_counter += 1
                if patience_counter >= patience:
                    if verbose:
                        print(f"    [Early Stopping] Parando na época {epoch + 1}/{config.epochs} (sem melhoria relevante por {patience} épocas)")
                    weights = best_weights
                    if best_K_tensor is not None:
                        K_tensor = best_K_tensor
                    break
        
        if verbose and ((epoch + 1) % 25 == 0 or epoch == 0 or epoch == config.epochs - 1):
            print(f"    Época {epoch+1:03d}/{config.epochs} | Perda: {loss.item():.4f} (Rec: {rec.item():.4f}, Dist: {dist.item():.4f}) | gamma_t: {gamma_current:.4f}")

    end_time = time.time()
    if verbose:
        print(f"  [Concluído {model_name} em {end_time - start_time:.2f}s | Perda Final: {history['loss'][-1]:.4f} | Gamma Final: {gamma_current:.4f}]")
    
    return weights, history, K_tensor.detach()
