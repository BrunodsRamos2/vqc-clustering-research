"""Pairwise inverse-circuit reference for validation only."""
import pennylane as qml
import torch
def setup_quantum_model(config):
    # Inicializa o dispositivo quântico simulado com n_qubits
    # Equação do Estado Inicial: |0⟩^{\otimes n}
    dev = qml.device("default.qubit", wires=config.n_qubits)
    def quantum_embedding(weights, x):
        n_features = x.shape[1]
        for layer in weights:
            for qubit in range(config.n_qubits):
                feature = x[:, qubit % n_features]
                qml.RY(layer[qubit, 0] * feature + layer[qubit, 1], wires=qubit)
                qml.RZ(layer[qubit, 2] * feature, wires=qubit)
            if config.n_qubits > 1:
                for qubit in range(config.n_qubits):
                    qml.CNOT(wires=[qubit, (qubit + 1) % config.n_qubits])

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
    if X_data.ndim != 2 or len(X_data) == 0 or batch_size < 1:
        raise ValueError("Expected nonempty 2D data and positive batch_size")
    N = len(X_data)
    if N == 1:
        return torch.ones((1, 1), dtype=X_data.dtype, device=X_data.device)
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
