import pennylane as qml
import torch

try:
    dev = qml.device("lightning.gpu", wires=2)
    print("lightning.gpu found successfully!")
except Exception as e:
    print(f"Failed to load lightning.gpu: {e}")

print(f"PyTorch CUDA available: {torch.cuda.is_available()}")
