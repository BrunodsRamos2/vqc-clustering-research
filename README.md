# Unsupervised Quantum Variational Learning based on Kernel Alignment (UQVL-KA)

Repositório oficial do projeto de pesquisa de Mestrado sobre agrupamento quântico não-supervisionado usando circuitos quânticos variacionais (VQC) e alinhamento de kernel adaptativo em variedades geodésicas.

---

## 📌 Datasets Suportados

O projeto dá suporte a 8 conjuntos de dados padronizados:

* **Sintéticos (4)**: `moons`, `circles`, `pinwheel_2d`, `varied`
* **Reais (4)**: `iris`, `wine`, `breast_cancer`, `digits`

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

### 1. Benchmark Estatístico Principal (VQC & UKML)

O arquivo `main.py` serve como ponto de entrada unificado para rodar o benchmark estatístico completo:

```bash
# Execução padrão (10 rodadas independentes em todos os 8 datasets)
uv run python main.py --n-runs 10 --epochs 100 --layers 10

# Execução com Gamma Adaptativo (GradNorm)
uv run python main.py --n-runs 10 --epochs 100 --use-dynamic-gamma

# Execução em datasets específicos
uv run python main.py --datasets moons circles iris --n-runs 5
```

#### Flags de Linha de Comando Disponíveis:
* `--datasets`: Lista de datasets a executar (padrão: todos os 8).
* `--n-runs`: Número de execuções independentes com seeds distintas (padrão: `10`).
* `--n-samples`: Quantidade de pontos por dataset (padrão: `150`).
* `--epochs`: Número de épocas de treinamento por modelo (padrão: `100`).
* `--layers`: Profundidade do circuito quântico $L$ (padrão: `10`).
* `--gammas`: Grade de valores do hiperparâmetro de escala $\gamma$ (padrão: `0.001 0.01 0.1 1.0`).
* `--use-dynamic-gamma`: Ativa o ajuste adaptativo dinâmico do parâmetro via GradNorm.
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
    ├── raw_data/                      # Métrica detalhada rodada por rodada (runs_metrics_raw.csv)
    └── reports/                       # Resumos estatísticos (statistical_summary.csv, hypothesis_tests.csv e statistical_report.md)
```

---

## 🧪 Testes de Unidade

Para validar a integridade dos módulos e data loaders:

```bash
uv run python -m unittest discover tests
```