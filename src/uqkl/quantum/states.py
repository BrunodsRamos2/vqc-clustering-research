"""Kernels exatos de fidelidade para simulação ideal, com estados reutilizados.
O mesmo embedding RY/RZ + anel CNOT do src/model.py é preservado.
"""
import torch
import pennylane as qml

def gram_kernel(states, dtype):
    K=(states@states.conj().T).abs().square().to(dtype)
    # Igual ao original: diagonal unitária constante.
    eye=torch.eye(len(states),device=states.device,dtype=dtype)
    return K*(1-eye)+eye

def pennylane_state_kernel(n_qubits):
    dev=qml.device('default.qubit',wires=n_qubits)
    @qml.qnode(dev,interface='torch',diff_method='backprop')
    def state(X,w):
        for layer in w:
            for wire in range(n_qubits):
                feature=X[:,wire%X.shape[1]]
                qml.RY(layer[wire,0]*feature+layer[wire,1],wires=wire)
                qml.RZ(layer[wire,2]*feature,wires=wire)
            if n_qubits>1:
                for wire in range(n_qubits):qml.CNOT(wires=[wire,(wire+1)%n_qubits])
        return qml.state()
    return lambda X,w:gram_kernel(state(X,w),X.dtype)

