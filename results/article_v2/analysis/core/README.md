# Article artifacts

Generated offline from validated saved predictions; no retraining.

- Benchmark: 3,360 runs, 16 datasets, 7 models, 30 seeds.
- Ablation: 900 runs, 5 datasets, 6 scenarios, 30 seeds.
- Primary inference: dataset means, all 16 datasets; 11 Holm contrasts.
- Real/synthetic subsets: secondary, separate families of 11.
- Ablation: paired seeds within dataset; one family of 30 Holm contrasts.
- Wilcoxon: exact conditional sign distribution via rank-sum dynamic programming, average tied ranks, zero differences discarded, bilateral. All-zero differences: p=1.
- Bootstrap: 10,000 paired resamples, seed 2026, marginal percentile 95% intervals.
- NMI, tops, geometry per dataset and internal metrics are descriptive.
- Tops select maximal ARI then lowest seed; all other metrics from that run.
- Ablation time includes diagnostics; time excluding diagnostics is only a subtraction estimate.
- Gradient means average within run first. Cosines undefined for zero gradients remain missing.
- Same seeds across suites are not independent replications.
- Tables are standalone longtable fragments (requires longtable and UTF-8); CSV companions retain numeric precision. Wide tables may require landscape formatting at manuscript integration. No files in paper/ were overwritten.

Run audits preserve paths and data hashes. Source manifests retain the collected code hashes; differing hashes between suites are recorded, not erased. New scientific conclusions require interpretation of these artifacts.
