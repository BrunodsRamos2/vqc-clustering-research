import pennylane as qml
import torch
import time

def setup_quantum_model(config):
    dev = qml.device("default.qubit", wires=config.n_qubits)
    
    def quantum_embedding(weights, x):
        for W in weights:
            for i in range(config.n_qubits):
                # Handle cases where feature dimension differs from n_qubits
                feature_idx = i % x.shape[1]
                qml.RY(W[i, 0] * x[:, feature_idx] + W[i, 1], wires=i)
                qml.RZ(W[i, 2] * x[:, feature_idx], wires=i)
            if config.n_qubits > 1:
                for i in range(config.n_qubits):
                    qml.CNOT(wires=[i, (i + 1) % config.n_qubits])
                    
    @qml.qnode(dev, interface="torch", diff_method="backprop")
    def kernel_qnode(x1, x2, weights):
        quantum_embedding(weights, x1)
        qml.adjoint(quantum_embedding)(weights, x2)
        return qml.probs(wires=range(config.n_qubits))
        
    return kernel_qnode

def generate_kernel_matrix(X_data, weights, kernel_qnode):
    N = len(X_data)
    X1_batch = X_data.repeat_interleave(N, dim=0)
    X2_batch = X_data.repeat(N, 1)
    probs = kernel_qnode(X1_batch, X2_batch, weights)
    return probs[:, 0].reshape(N, N)

def umkl_cost(weights, X_data, M_data, D_data, gamma, kernel_qnode):
    K_theta = generate_kernel_matrix(X_data, weights, kernel_qnode)
    
    K_masked = K_theta * D_data
    row_sums = torch.sum(K_masked, dim=1, keepdim=True) + 1e-8
    K_norm = K_masked / row_sums
    
    K_norm = K_norm.to(X_data.dtype)
    
    R = X_data - torch.matmul(K_norm, X_data)
    reconstruction_error = torch.mean(R**2)
    distortion = gamma * torch.mean(K_theta * M_data)
    
    return reconstruction_error + distortion, reconstruction_error, distortion, K_theta

def train_model(config, X_tensor, M_tensor, D_tensor, kernel_qnode, device):
    torch.manual_seed(config.seed)
    weights = torch.randn(config.layers, config.n_qubits, 3, device=device, requires_grad=True)
    weights.data *= 0.5 
    
    opt = torch.optim.Adam([weights], lr=config.learning_rate, weight_decay=config.weight_decay)
    
    history = {'loss': [], 'rec': [], 'dist': []}
    
    print("Iniciando treinamento UMKL...")
    start_time = time.time()
    
    for epoch in range(config.epochs):
        opt.zero_grad()
        loss, rec, dist, K_tensor = umkl_cost(weights, X_tensor, M_tensor, D_tensor, config.gamma, kernel_qnode)
        loss.backward()
        opt.step()
        
        history['loss'].append(loss.item())
        history['rec'].append(rec.item())
        history['dist'].append(dist.item())
        
        if (epoch + 1) % 10 == 0 or epoch == 0:
            print(f"Epoch {epoch+1}/{config.epochs} | Loss: {loss.item():.4f} | Rec: {rec.item():.4f} | Dist: {dist.item():.4f}")

    end_time = time.time()
    print(f"\\nTreinamento finalizado em {end_time - start_time:.2f} segundos!")
    
    return weights, history, K_tensor.detach()
