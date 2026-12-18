"""Classical nonlinear RBF kernel compatible with the shared UQKL trainer."""
import math
import torch
from torch.nn import functional as F


class MLPKernel:
    """d -> h tanh -> d, with fixed RBF width one and no output bias.

    Output translation cancels in pair distances, so an output bias would
    introduce parameters that cannot learn the kernel. Width minimizes the
    parameter-count gap to the reference circuit, without using labels.
    """
    def __init__(self, input_dimension, reference_parameters):
        self.d = int(input_dimension)
        if self.d < 1 or reference_parameters < 1:
            raise ValueError("Positive dimensions and parameter budget required")
        self.h = max(1, int(math.floor(reference_parameters / (2 * self.d + 1) + .5)))
        self.n_parameters = self.h * (2 * self.d + 1)

    def initial_weights(self, seed, dtype=torch.float32):
        generator = torch.Generator().manual_seed(seed)
        parts = []
        for shape, fan_in in [((self.h, self.d), self.d), ((self.h,), self.d), ((self.d, self.h), self.h)]:
            bound = 1 / math.sqrt(fan_in)
            parts.append(torch.empty(shape, dtype=dtype).uniform_(-bound, bound, generator=generator).flatten())
        return torch.cat(parts)

    def embedding(self, X, weights):
        if X.shape[1] != self.d or weights.shape != (self.n_parameters,):
            raise ValueError("Input or parameter shape mismatch")
        cut = self.h * self.d
        W1 = weights[:cut].reshape(self.h, self.d)
        b1 = weights[cut:cut + self.h]
        W2 = weights[cut + self.h:].reshape(self.d, self.h)
        return F.linear(torch.tanh(F.linear(X, W1, b1)), W2)

    def kernel(self, X, weights):
        z = self.embedding(X, weights)
        squared = (z[:, None, :] - z[None, :, :]).square().sum(dim=-1)
        return torch.exp(-.5 * squared)
