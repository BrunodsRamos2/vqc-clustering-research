import torch
import numpy as np
import time
from src.uqkl.quantum.kernel import generate_kernel_matrix
from src.uqkl.objectives.cost import uqkl_cost

def train_model(config, X_tensor, M_tensor, D_tensor, kernel_qnode, device, model_name="VQC Model", verbose=False, collect_diagnostics=False, initial_weights=None):
    """Optimize the requested objective and return the best evaluated checkpoint.

    min_delta is relative to the patience reference; min_delta_abs is its
    absolute floor. Every strict improvement updates the checkpoint.
    """
    mode = getattr(config, "cost_mode", "full")
    if mode not in {"full", "rec_only", "dist_only", "untrained"}:
        raise ValueError(f"Unknown cost mode: {mode}")
    if config.epochs < 0 or config.patience < 1:
        raise ValueError("epochs must be nonnegative and patience positive")
    config.__post_init__()
    if X_tensor.ndim != 2 or len(X_tensor) < 2 or X_tensor.shape[1] < 1:
        raise ValueError("Training requires at least two samples and one feature")
    if any(t.shape != (len(X_tensor), len(X_tensor)) for t in (M_tensor, D_tensor)):
        raise ValueError("Distance and neighborhood matrices must match sample count")
    if not all(torch.isfinite(t).all() for t in (X_tensor, M_tensor, D_tensor)):
        raise ValueError("Training inputs must be finite")
    torch.manual_seed(config.seed)
    n_params = 3
    if initial_weights is None:
        weights = (0.5 * torch.randn(config.layers, config.n_qubits, n_params,
                                    device=device, dtype=X_tensor.dtype)).requires_grad_()
    else:
        weights = initial_weights.detach().to(device=device, dtype=X_tensor.dtype).clone()
        if weights.numel() == 0 or not torch.isfinite(weights).all():
            raise ValueError("Initializer must contain finite parameters")
        weights.requires_grad_()
    history = {"loss": [], "rec": [], "dist": [], "gamma": [],
               "stop_reason": "untrained" if mode == "untrained" else "max_epochs",
               "best_epoch": 0, "initial_weights": weights.detach().clone()}
    if mode == "untrained":
        with torch.no_grad():
            K = generate_kernel_matrix(X_tensor, weights, kernel_qnode)
        return weights.detach(), history, K.detach()

    if collect_diagnostics:
        history["diagnostics"] = []
        history["diagnostic_time_sec"] = 0.0
    opt = torch.optim.Adam([weights], lr=config.learning_rate, weight_decay=config.weight_decay, betas=(0.9, 0.999), eps=1e-8, amsgrad=False)
    indices = torch.triu_indices(len(X_tensor), len(X_tensor), offset=1, device=device)
    kwargs = dict(M_scaled=M_tensor / (torch.max(M_tensor) + 1e-8),
                  X1_sub=X_tensor[indices[0]], X2_sub=X_tensor[indices[1]],
                  triu_indices=indices, cost_mode=mode)
    def evaluate():
        return uqkl_cost(weights, X_tensor, M_tensor, D_tensor, config.gamma,
                         kernel_qnode, **kwargs)
    best_loss = float("inf")
    best_weights = weights.detach().clone()
    reference = None
    stale = 0
    relative = getattr(config, "min_delta", 1e-4)
    absolute = getattr(config, "min_delta_abs", 1e-8)
    if relative < 0 or absolute < 0:
        raise ValueError("Early stopping tolerances must be nonnegative")
    # Evaluate initialization, then each post-update state including the last one.
    for step in range(config.epochs + 1):
        opt.zero_grad()
        loss, rec, dist, K = evaluate()
        if collect_diagnostics and step % getattr(config, 'gradient_every', 1) == 0:
            diagnostic_start = time.perf_counter()
            # autograd.grad does not populate .grad or advance the optimizer/RNG.
            dist_unweighted = torch.mean(K * kwargs["M_scaled"])
            g_rec = torch.autograd.grad(rec, weights, retain_graph=True)[0].detach()
            g_dist = torch.autograd.grad(dist_unweighted, weights, retain_graph=True)[0].detach() * config.gamma
            nr, nd = torch.linalg.vector_norm(g_rec), torch.linalg.vector_norm(g_dist)
            cosine = (float(torch.sum(g_rec * g_dist) / (nr * nd))
                      if nr > 0 and nd > 0 else None)
            active = (g_rec if mode == "rec_only" else g_dist if mode == "dist_only" else g_rec + g_dist)
            history["diagnostics"].append({
                "epoch": step, "rec": float(rec.detach()),
                "dist_unweighted": float(dist_unweighted.detach()),
                "dist_weighted": float(dist.detach()), "gamma": config.gamma,
                "grad_rec_norm": float(nr), "grad_dist_weighted_norm": float(nd),
                "grad_cosine": cosine, "grad_active_norm": float(torch.linalg.vector_norm(active)),
                "weight_displacement": float(torch.linalg.vector_norm(weights.detach() - history["initial_weights"])),
            })
            history["diagnostic_time_sec"] += time.perf_counter() - diagnostic_start
        value = float(loss.detach())
        if not np.isfinite(value):
            raise FloatingPointError("Nonfinite quantum objective")
        if value < best_loss:
            best_loss = value
            best_weights = weights.detach().clone()
            history["best_epoch"] = step
        if step == 0:
            history['initial_state'] = {'loss': value, 'rec': float(rec.detach()),
                                        'dist': float(dist.detach()), 'gamma': config.gamma}
        if step > 0:
            history["loss"].append(value)
            history["rec"].append(float(rec.detach()))
            history["dist"].append(float(dist.detach()))
            history["gamma"].append(config.gamma)
        if reference is None or reference - value > max(absolute, relative * abs(reference)):
            reference = value
            stale = 0
        else:
            stale += 1
        if getattr(config, "use_early_stopping", True) and stale >= config.patience:
            history["stop_reason"] = "early_stopping"
            break
        if step == config.epochs:
            break
        if verbose and step % 25 == 0:
            print(f"  {model_name}: step={step}, loss={value:.6g}, mode={mode}")
        loss.backward()
        opt.step()
    with torch.no_grad():
        K = generate_kernel_matrix(X_tensor, best_weights, kernel_qnode)
    history["best_loss"] = best_loss
    return best_weights, history, K.detach()
