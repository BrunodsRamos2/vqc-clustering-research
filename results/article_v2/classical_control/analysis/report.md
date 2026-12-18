# Classical matched-objective control

Completed evaluations: 1440/1440.
Trained runs: 960; untrained controls: 480.

Identical saved X, B and M verified for each trained quantum/classical pair. Reconstruction targets the original preprocessed X, not the learned MLP embedding.

The full grid is complete. The two planned aggregate contrasts use 16 dataset means and their own Holm correction family; see aggregate_contrasts.csv.

Training uses the shared active loss, coupled Adam, stopping and checkpoint rules. MLP initialization differs from the circuit; approximate parameter-count matching does not establish equal expressive capacity. Equal optimizer settings do not guarantee equally favorable optimization.

Recorded classical timing measures the current implementation and is not a controlled hardware-speed comparison with historical quantum timings.

## ARI means

| Dataset | mlp_rbf_euc | mlp_rbf_geo | mlp_rbf_untrained | uqkl_euc | uqkl_geo |
|---|---:|---:|---:|---:|---:|
| blobs | 0.831 | 0.816 | 0.724 | 0.883 | 0.885 |
| breast_cancer | 0.399 | 0.465 | 0.322 | 0.384 | 0.439 |
| circles | -0.005 | -0.005 | 0.011 | -0.004 | 0.933 |
| digits | 0.236 | 0.230 | 0.305 | 0.386 | 0.393 |
| ecoli | 0.307 | 0.317 | 0.383 | 0.401 | 0.395 |
| glass | 0.180 | 0.175 | 0.192 | 0.208 | 0.202 |
| ionosphere | 0.023 | 0.018 | 0.033 | 0.130 | 0.120 |
| iris | 0.839 | 0.860 | 0.477 | 0.714 | 0.720 |
| moons | 0.487 | 0.498 | 0.320 | 0.552 | 0.916 |
| parkinsons | 0.123 | 0.095 | 0.067 | 0.236 | 0.200 |
| pinwheel_2d | 0.412 | 0.452 | 0.490 | 0.755 | 0.655 |
| sonar | 0.001 | 0.002 | 0.016 | 0.033 | 0.024 |
| three_circles | 0.202 | 0.212 | 0.112 | 0.222 | 0.399 |
| varied | 0.687 | 0.673 | 0.643 | 0.757 | 0.753 |
| vehicle | 0.075 | 0.076 | 0.075 | 0.087 | 0.089 |
| wine | 0.694 | 0.662 | 0.568 | 0.816 | 0.811 |
