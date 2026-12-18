# Offline revision analysis

All inputs are saved observations; no training or label-guided model selection.

## Matched-objective MLP

| geometry | n_datasets | mean_delta | ci95_low | ci95_high | p_raw | p_holm |
|---|---|---|---|---|---|---|
| euclidean | 16 | -0.066779 | -0.11622 | -0.022449 | 0.0062866 | 0.0062866 |
| geodesic | 16 | -0.1492 | -0.28327 | -0.052593 | 0.0026855 | 0.0053711 |

## Graph diagnostics (focused datasets)

| block | dataset | k | n | graph_components | disconnected_pair_fraction | cross_class_edge_fraction | component_class_ari | ari |
|---|---|---|---|---|---|---|---|---|
| benchmark | circles | 5 | 30 | 1.9667 | 0.48576 | 6.6667e-05 | 0.96667 | 0.93306 |
| benchmark | moons | 5 | 30 | 2.7333 | 0.52709 | 6.6667e-05 | 0.81702 | 0.91612 |
| neighbors | circles | 3 | 10 | 6.2 | 0.72611 | 0 | 0.55164 | 0.42971 |
| neighbors | circles | 5 | 10 | 1.9 | 0.45226 | 0.0002 | 0.9 | 0.89959 |
| neighbors | circles | 10 | 10 | 1 | 0 | 0.0032 | 0 | -0.0025753 |
| neighbors | circles | 20 | 10 | 1 | 0 | 0.12392 | 0 | -0.004242 |
| neighbors | moons | 3 | 10 | 9.4 | 0.80525 | 0 | 0.39257 | 0.71427 |
| neighbors | moons | 5 | 10 | 2.9 | 0.51591 | 0.0001 | 0.77252 | 0.90506 |
| neighbors | moons | 10 | 10 | 1.3 | 0.15075 | 0.00085 | 0.3 | 0.70713 |
| neighbors | moons | 20 | 10 | 1 | 0 | 0.016075 | 0 | 0.58326 |

## Full minus Dist-Only descriptive diagnostics

| dataset | geometry | kernel_relative_frobenius | delta_ari | delta_nmi | delta_rec | delta_dist_weighted | delta_neighbor_overlap | delta_local_affinity | delta_offdiag_affinity_std | delta_kernel_knn_components |
|---|---|---|---|---|---|---|---|---|---|---|
| breast_cancer | euc | 0.17966 | 0.077543 | 0.068228 | -0.0063742 | -8.552e-05 | -0.0011667 | 0.014869 | 0.010176 | 0 |
| breast_cancer | geo | 0.18071 | 0.11161 | 0.086394 | -0.0068431 | -0.00056661 | 0.0089333 | 0.011474 | 0.0092298 | 0 |
| circles | euc | 0.01264 | 7.3466e-05 | 5.3091e-05 | -1.1843e-07 | -2.5621e-05 | -0.0025 | -5.2492e-06 | 0.00014942 | 0 |
| circles | geo | 0.050569 | -2.4515e-05 | -1.7173e-05 | -2.1601e-06 | -0.00016503 | 0.0016333 | -0.00027496 | -0.00018957 | 0 |
| digits | euc | 0.12091 | -0.0070753 | -0.00096895 | -0.001021 | -0.00038293 | 0.0017667 | -0.0032652 | -0.0015434 | 0 |
| digits | geo | 0.14953 | 0.0012897 | 0.00019361 | -0.001267 | -0.00040987 | 0.0032667 | -0.0036729 | -0.0015771 | 0 |
| moons | euc | 0.013315 | -0.0018896 | -0.0017107 | -4.6409e-07 | 2.6079e-05 | -0.0017667 | -4.1322e-05 | -0.00026765 | 0 |
| moons | geo | 0.0061494 | 2.6801e-09 | 0.00033061 | -2.4745e-07 | -1.3222e-05 | 0 | -2.259e-05 | -3.0895e-05 | 0 |
| wine | euc | 0.097457 | -0.00072556 | -0.00058589 | -0.0010725 | -0.0002965 | 0.0074532 | -0.0053631 | -0.0035335 | 0 |
| wine | geo | 0.08958 | 0.002906 | 0.0025118 | -0.00095061 | -0.00033449 | 0.0061049 | -0.0058009 | -0.0036587 | 0 |

Gradient rows: 22903. Shading is IQR, not a confidence interval; seed counts decline after stopping. Component gradients exclude Adam regularization.

Kernel neighbors are the top k off-diagonal affinities, with deterministic index tie handling and union symmetrization. Neighbor overlap targets the fixed ambient reconstruction neighborhood, not ground truth. This is descriptive and does not prove equivalence or mechanism.
