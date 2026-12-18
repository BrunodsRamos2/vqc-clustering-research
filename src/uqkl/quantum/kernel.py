"""Select ideal fidelity implementation without changing the embedding."""
from .states import pennylane_state_kernel
from .reference import setup_quantum_model as setup_reference, generate_kernel_matrix as generate_reference

def setup_quantum_model(config):
    backend=getattr(config,'backend','state')
    if backend=='pairs': return setup_reference(config)
    if backend!='state': raise ValueError(f'Unknown backend: {backend}')
    class StateKernel:
        def __init__(self): self.kernel=pennylane_state_kernel(config.n_qubits)
    return StateKernel()

def generate_kernel_matrix(X_data,weights,kernel_qnode,**kwargs):
    if hasattr(kernel_qnode,'kernel'): return kernel_qnode.kernel(X_data,weights)
    return generate_reference(X_data,weights,kernel_qnode,**kwargs)
