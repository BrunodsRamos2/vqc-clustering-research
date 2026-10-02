# Unsupervised Quantum Variational Learning based on Kernel Alignment (UQVL-KA)

Repositório oficial do projeto de pesquisa de Mestrado sobre agrupamento quântico não-supervisionado usando circuitos quânticos variacionais (VQC) e alinhamento de kernel adaptativo em variedades geodésicas.

---

## 📌 Datasets Suportados

O projeto dá suporte a 16 conjuntos de dados padronizados (6 sintéticos e 10 reais):

* **Sintéticos (6)**: `moons`, `circles`, `three_circles`, `pinwheel_2d`, `blobs`, `varied`
* **Reais (10)**: `iris`, `wine`, `breast_cancer`, `digits`, `sonar`, `vehicle`, `glass`, `ecoli`, `ionosphere`, `parkinsons`

---

## 🛠️ Configuração do Ambiente

Este projeto utiliza o gerenciador de pacotes [`uv`](https://github.com/astral-sh/uv) para gerenciamento rápido de ambiente virtual e dependências Python 3.12.

```bash
# 1. Instalar as dependências do projeto
uv sync

# 2. Ativar o ambiente virtual (opcional)
source .venv/bin/activate
```

---

## 🚀 Como Executar os Experimentos

### 1. Benchmark Estatístico Principal (Protocolo Estritamente Não-Supervisionado)

O arquivo `run_statistical_benchmark.py` executa os 7 modelos avaliados sob regras não-supervisionadas padronizadas de literatura (Heurística da Mediana para RBF, Método do Cotovelo para DBSCAN, $k=5$ para Spectral KNN e $\gamma = 10.0$ a priori para modelos quânticos e UMKL):

```bash
# Execução completa (30 rodadas em todos os 16 datasets com os 7 modelos)
uv run python run_statistical_benchmark.py --n-runs 30 --epochs 200 --layers 10

# Execução em datasets específicos
uv run python run_statistical_benchmark.py --datasets moons circles iris --n-runs 30
```

#### Flags de Linha de Comando Disponíveis:
* `--datasets`: Lista de datasets a executar (padrão: todos os 16).
* `--n-runs`: Número de execuções independentes com seeds distintas (padrão: `30`).
* `--n-samples`: Quantidade de pontos por dataset (padrão: `200`).
* `--epochs`: Número de épocas de treinamento quântico (padrão: `200`).
* `--layers`: Profundidade do circuito quântico $L$ (padrão: `10`).
* `--gammas`: Grade de fatores de penalidade $\gamma$ (padrão: `10.0`).
* `--output-dir`: Diretório base para salvar resultados (padrão: `results/statistical_benchmark`).

---

### 2. Execução dos Baselines Clássicos & Gráficos do Artigo

Para recalcular as métricas dos baselines clássicos (Spectral RBF, LLE + Spectral, Kernel PCA, VQC não-treinado) e gerar os gráficos de fronteira de decisão:

```bash
# Tabela de resultados dos baselines clássicos
uv run python paper/run_classical_baselines.py

# Gráficos de fronteiras de decisão
uv run python paper/generate_classical_plots.py
```

---

## 📂 Estrutura de Diretórios de Resultados (`results/`)

Todos os outputs gerados pelas execuções são organizados de forma hierárquica dentro da pasta `results/`:

```text
results/
├── baselines/
│   ├── figures/                       # Gráficos PNG das fronteiras de decisão dos baselines
│   └── classical_baselines_results.csv# Tabela CSV com métricas dos baselines clássicos
├── analysis_figures/                  # Figuras e tabelas LaTeX exportadas pelos notebooks
└── statistical_benchmark/
    ├── kernels/                       # Matrizes K_opt em formato comprimido .npz (para todas as N rodadas)
    ├── plots/                         # Painéis comparativos 2D/3D, curvas de sensibilidade a gamma e boxplots
    ├── raw_data/                      # Bases de dados CSV (runs_metrics_unsupervised.csv e runs_metrics_raw.csv)
    └── reports/                       # Resumos estatísticos (statistical_summary.csv, hypothesis_tests.csv e statistical_report.md)
```

---

## 🧪 Testes de Unidade

Para validar a integridade dos módulos e data loaders:

```bash
uv run python -m unittest discover tests
```