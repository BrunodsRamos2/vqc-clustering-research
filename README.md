# UQKL clustering research

Framework modular de clustering com kernels de fidelidade quântica, objetivo de reconstrução/distorção e baselines clássicos. Protocolo principal WD=0,01; experimentos novos de sensibilidade não alteram as coleções existentes.

## Estrutura

- src/uqkl/: data, geometry, quantum, objectives, training, baselines, experiments, storage e analysis.
- configs/: defaults, datasets e seis grades executáveis.
- scripts/: interfaces de execução, auditoria e análise.
- paper_guide/: roteiro atualizado, protocolo e mapa de evidências.
- paper/: manuscrito ativo; articles/: fontes; data_cache/: cache preservado.
- results/uqkl_euc_geo_v1/: fontes históricas preservadas.
- results/article_v2/: novas coleções e análises.
- backup/: guias, scripts, código/testes originais, notebook e documentação histórica.

## Executar

Use o ambiente existente, sem reinstalar dependências para rodar o projeto:

```bash
.venv/bin/python scripts/validate_backend.py
.venv/bin/python scripts/run_article_suite.py --dry-run
.venv/bin/python scripts/run_article_suite.py
.venv/bin/python scripts/audit_results.py
.venv/bin/python scripts/analyze_results.py
```

A suíte coleta os blocos declarados e reaproveita resultados compatíveis. Ela não inicia a análise automaticamente. Retomada é automática por execução concluída, com hashes; configuração/código alterados exigem outra raiz de saída. Runs parcialmente gravadas são preservadas em incomplete/ e recalculadas desde o começo.

Scripts individuais: run_benchmark.py, run_ablation.py, run_weight_decay.py, run_gamma.py, run_neighbors.py e run_depth.py. Flags: --config, --dry-run, --limit, --output-root, --no-reuse, --datasets, --seeds, --epochs, --layers e --n-samples. --limit limita quantas execuções novas ou importadas são processadas naquela chamada, não muda a grade científica.

O controle clássico treinável MLP + RBF usa a mesma perda e os dados salvos do benchmark. Veja [o protocolo](docs/CLASSICAL_CONTROL.md). Execute `scripts/run_classical_control.py --stage pilot` para cinco datasets e cinco sementes ou `--stage full` para a grade completa; execuções concluídas são reutilizadas. Resultados ficam em `results/article_v2/classical_control/`.

```bash
.venv/bin/python scripts/run_weight_decay.py --dry-run
.venv/bin/python scripts/run_gamma.py --datasets moons --seeds 42 --epochs 2 --output-root results/smoke --limit 2
.venv/bin/python scripts/audit_results.py --root results/smoke --allow-incomplete
.venv/bin/python scripts/analyze_results.py --core-only
```

Análise core usa explicitamente o benchmark/ablação históricos com30 seeds. --historical-root muda suas fontes; --supplement-only analisa WD/gamma/k/L completos; --output-dir escolhe nova saída. Análises core recusam sobrescrever saída existente.

## Contagens e configuração

Benchmark3360 e ablação900 já existem. Faltam625 treinos WD0,400 gamma,300 vizinhos e500 profundidade, mais250 controles sem treino:1825 treinos novos. As grades reutilizam referencias gamma1/k5/L10, e os125 WD0 do piloto em ../poc/results/weight_decay_paired. Não mover/apagar essas fontes antes de importar suas runs.

CPU/um thread, PennyLane state reuse, float32; L10/k5/gamma1/WD0,01, Adam lr0,05, até200 atualizações e early stopping25. configs/defaults.json e configs/datasets.json são ativos; config.json é snapshot legado. Gamma/vizinhos/camadas mudam separadamente conforme configs/experiments/. Maior ARI não é usado para ajustar hiperparâmetros.

## Testes e arquivos

```bash
MPLCONFIGDIR=/private/tmp/uqkl-mpl .venv/bin/python -m unittest discover -s tests -v
```

Cada run grava JSON/CSV/NPZ e commit.json com checksums. Nenhum serviço MLflow é usado. Manifestos registram código, versões, contagens, plano e status. Módulos src/*.py e scripts/run_ablation_study.py são aliases pequenos para compatibilidade; código científico ativo está em src/uqkl/. Entrypoints antigos estão em backup/.

O paper_guide/ descreve as perguntas, testes estatísticos e produtos esperados. As coleções antigas não devem ser somadas como observações independentes quando compartilham a mesma condição/seed.

Uma análise core existente e completa pode ser reaproveitada após conferir hashes dos inputs, código e outputs; outras versões exigem --output-dir novo. Profundidade coleta gradientes a cada10 épocas nas condições Full; referências antigas têm diagnóstico mais denso.

Análises complementares de conectividade, Full/Dist-Only, gradientes e custo computacional: [protocolo da revisão](docs/REVISION_EXPERIMENTS.md). O [plano do artigo](docs/ARTICLE_REVISION_PLAN.md) registra escopo e critérios de conclusão.

A revisão foi concluída: [resultados e limites](docs/REVISION_RESULTS.md). O pacote local compacto de reprodução fica em `release/uqkl_reproducibility_20261010.zip`; ele não duplica observações ou kernels completos.


Revisão do artigo: [auditoria Breast Cancer e robustez MLP](docs/P0_REVISION_RESULTS.md).
