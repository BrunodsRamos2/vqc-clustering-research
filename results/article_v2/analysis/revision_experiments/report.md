# Supplemental experiments

## Infinity convention

| dataset | model | infinity_factor | n | ari_mean | ari_std | n_reused |
|---|---|---|---|---|---|---|
| circles | uqkl_geo | 1 | 10 | 0.78381 | 0.41786 | 1 |
| circles | uqkl_geo | 2 | 10 | 0.89959 | 0.31754 | 10 |
| circles | uqkl_geo | 4 | 10 | 0.89959 | 0.31754 | 1 |
| circles | uqkl_geo_dist_only | 1 | 10 | 0.78389 | 0.41771 | 1 |
| circles | uqkl_geo_dist_only | 2 | 10 | 0.89966 | 0.31731 | 10 |
| circles | uqkl_geo_dist_only | 4 | 10 | 0.89966 | 0.31731 | 1 |
| moons | uqkl_geo | 1 | 10 | 0.89692 | 0.14683 | 1 |
| moons | uqkl_geo | 2 | 10 | 0.90506 | 0.15327 | 10 |
| moons | uqkl_geo | 4 | 10 | 0.88972 | 0.17283 | 1 |
| moons | uqkl_geo_dist_only | 1 | 10 | 0.89692 | 0.14683 | 1 |
| moons | uqkl_geo_dist_only | 2 | 10 | 0.90506 | 0.15327 | 10 |
| moons | uqkl_geo_dist_only | 4 | 10 | 0.88972 | 0.17283 | 1 |

## Same-host runtime (median times/updates; mean ARI over five seeds)

| dataset | geometry | method | pipeline_time_sec | training_time_sec | geometry_time_sec | clustering_time_sec | updates | kernel_forward_sec | backward_sec | adam_update_sec | process_peak_rss_mb | ari |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| breast_cancer | euclidean | mlp | 0.036707 | 0.020841 | 0.0013615 | 0.014475 | 37 | 0.00027933 | 0.0002065 | 2.9125e-05 | 454.67 | 0.38309 |
| breast_cancer | euclidean | quantum | 0.35198 | 0.33503 | 0.0013417 | 0.014579 | 27 | 0.0065197 | 0.005487 | 6.8625e-05 | 464.59 | 0.22012 |
| breast_cancer | geodesic | mlp | 0.039694 | 0.020849 | 0.0042073 | 0.01453 | 37 | 0.00026517 | 0.00020329 | 2.8333e-05 | 454.31 | 0.39844 |
| breast_cancer | geodesic | quantum | 0.38199 | 0.33443 | 0.0041867 | 0.014782 | 27 | 0.0065195 | 0.0054797 | 6.0875e-05 | 465 | 0.25583 |
| circles | euclidean | mlp | 0.039238 | 0.023496 | 0.0012275 | 0.014433 | 43 | 0.00028554 | 0.00017113 | 2.8125e-05 | 454.16 | -0.0044363 |
| circles | euclidean | quantum | 0.49372 | 0.4777 | 0.001212 | 0.014638 | 90 | 0.0030956 | 0.0023237 | 5.3542e-05 | 458.08 | -0.0039991 |
| circles | geodesic | mlp | 0.043302 | 0.026397 | 0.0024391 | 0.014411 | 48 | 0.00028958 | 0.00017129 | 2.8167e-05 | 454.27 | -0.0045001 |
| circles | geodesic | quantum | 0.85346 | 0.83665 | 0.0024313 | 0.014454 | 159 | 0.0030889 | 0.0022702 | 5.0959e-05 | 457.86 | 0.79917 |
| digits | euclidean | mlp | 0.040032 | 0.021084 | 0.001365 | 0.017784 | 37 | 0.00028454 | 0.00020129 | 2.9167e-05 | 454.41 | 0.28316 |
| digits | euclidean | quantum | 0.36957 | 0.34835 | 0.0013435 | 0.01818 | 27 | 0.0065192 | 0.0055167 | 6.3125e-05 | 464.7 | 0.34446 |
| digits | geodesic | mlp | 0.04348 | 0.021724 | 0.0040823 | 0.017844 | 38 | 0.00027754 | 0.00020354 | 2.9083e-05 | 454.67 | 0.29089 |
| digits | geodesic | quantum | 0.35755 | 0.33465 | 0.0040928 | 0.017996 | 27 | 0.0064721 | 0.0055171 | 6.4e-05 | 464.7 | 0.39679 |
| moons | euclidean | mlp | 0.040157 | 0.023827 | 0.0012123 | 0.014564 | 43 | 0.00029892 | 0.00017283 | 2.8416e-05 | 454.33 | 0.50463 |
| moons | euclidean | quantum | 0.48004 | 0.46421 | 0.001224 | 0.014619 | 88 | 0.0031371 | 0.002318 | 5.6084e-05 | 457.91 | 0.53227 |
| moons | geodesic | mlp | 0.041079 | 0.024521 | 0.0020631 | 0.014494 | 46 | 0.00028912 | 0.00017225 | 2.7625e-05 | 454.42 | 0.5105 |
| moons | geodesic | quantum | 0.66902 | 0.6523 | 0.0020961 | 0.01441 | 123 | 0.0031244 | 0.0023112 | 5.3e-05 | 458.05 | 0.88271 |
| wine | euclidean | mlp | 0.033701 | 0.018263 | 0.0011377 | 0.014615 | 38 | 0.00022633 | 0.00017471 | 2.9041e-05 | 453.58 | 0.6765 |
| wine | euclidean | quantum | 0.34408 | 0.32788 | 0.0011114 | 0.014746 | 27 | 0.0063787 | 0.0052271 | 5.7042e-05 | 461.38 | 0.85189 |
| wine | geodesic | mlp | 0.036026 | 0.018127 | 0.00335 | 0.014542 | 37 | 0.00022275 | 0.00017471 | 2.8583e-05 | 454.03 | 0.63287 |
| wine | geodesic | quantum | 0.34555 | 0.32742 | 0.0033989 | 0.014724 | 27 | 0.0063915 | 0.0052554 | 5.9667e-05 | 461.53 | 0.83631 |

Timing excludes imports, process startup, warm-up, microbenchmarks and original acquisition/preprocessing. Geometry, training and clustering are measured separately. One fresh CPU process per run, one PyTorch thread, float32 real tensors, fixed shuffled order. PennyLane statevectors are internally complex128; returned Gram matrices and MLP calculations are float32. OpenMP/OpenBLAS environment limits are one; no separate Accelerate thread measurement is claimed. The machine thermal state was not measured; timing is descriptive. RSS is process high-water memory including imports, warm-up and microbenchmarks, not isolated training memory. Raw epoch times are not available; seconds per update divide the full training timer, including initial and best-checkpoint evaluations. Kernel/backward microbenchmarks refer to initialization only and are not whole-trajectory averages. This is ideal classical simulation, not quantum-device cost.

No new hypothesis family was selected from these sensitivity/timing results.
