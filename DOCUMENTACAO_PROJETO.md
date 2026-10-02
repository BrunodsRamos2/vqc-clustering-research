# Documentação Técnica e Metodológica do Projeto de Mestrado

**Título da Pesquisa:** Agrupamento Quântico Não-Supervisionado Baseado em Alinhamento de Kernel Variacional (UQVL-KA)  
**Objetivo Principal:** Demonstrar a viabilidade e eficácia de construir algoritmos de agrupamento (*clustering*) não-supervisionado utilizando Circuitos Quânticos Variacionais (VQC) para a geração de matrizes de *kernel* adaptativas guiadas pelos dados (*data-driven kernels*).

---

## 1. Visão Geral e Propostas do Projeto

Em aprendizado de máquina clássico não-supervisionado, métodos tradicionais de *clustering* (como K-Means e Spectral Clustering com RBF padrão) dependem da escolha prévia de uma função de distância ou kernel fixo. Quando a estrutura subjacente dos dados possui geometria complexa ou variedades não-lineares (*manifolds*), distâncias em linha reta (Euclidianas) falham ao criar atalhos indevidos através do espaço livre.

Esta pesquisa propõe aprender a função de kernel quântica de forma 100% não-supervisionada através das seguintes duas abordagens principais:

1. **UKML Quântico Euclidiano (VQC-Euc)**:
   - Utiliza um circuito quântico variacional para aprender a representação dos dados otimizando a preservação da estrutura local e aplicando uma penalidade de distorção baseada na distância Euclidiana quadrática global $M_{euc}$.
2. **UQVL-KA Quântico Geodésico (Proposta Principal em Variedades)**:
   - Estende a formulação quântica substituindo a métrica Euclidiana por distâncias geodésicas quadráticas $M_{geo}$ calculadas via caminhos mínimos em grafos de vizinhança $k$-NN. Essa abordagem foi desenvolvida especificamente para resolver dados estruturados em *manifolds* não-convexos (ex: luas e círculos concêntricos), impedindo atalhos espaciais.

---

## 2. Fluxo Geral de Informação e Topologia Compartilhada

Para assegurar uma comparação isomórfica e rigorosa entre todos os algoritmos avaliados no projeto (clássicos e quânticos), a extração topológica inicial é **unificada e compartilhada**.

```mermaid
graph TD
    A["Dataset de Entrada X"] --> B["Pré-processamento: MinMaxScaler em [0, π]"]
    B --> C["Construção do Grafo k-NN: b_neighbors = 5"]
    C --> D["Matriz Indicadora de Vizinhança D (Compartilhada)"]
    C --> E1["Matriz M Euclidiana: M_ij = ||x_i - x_j||²"]
    C --> E2["Matriz M Geodésica: M_ij = [d_G(x_i, x_j)]² via Dijkstra"]
    
    D & E1 --> F1["Algoritmo 1: UKML Clássico (Zhuang 2011)"]
    D & E1 --> F2["Algoritmo 2: UKML Quântico Euclidiano (Proposta 1)"]
    D & E2 --> F3["Algoritmo 3: UQVL-KA Quântico Geodésico (Proposta 2)"]
    
    F1 --> G1["K_opt Clássico"] --> H1["Spectral Clustering"] --> I1["Labels Preditos ŷ"]
    F2 --> G2["K_opt Quântico Euc"] --> H2["Spectral Clustering"] --> I2["Labels Preditos ŷ"]
    F3 --> G3["K_opt Quântico Geod"] --> H3["Spectral Clustering"] --> I3["Labels Preditos ŷ"]
```

### Fundamentação da Vizinhança Fixa ($b\_neighbors$)
- A matriz de vizinhança $D$ é construída uma única vez no início do fluxo experimental a partir do espaço dos dados.
- Como $D$ estabelece o "esqueleto" topológico local para o cálculo dos pesos de reconstrução em **todos** os algoritmos (UKML Clássico, VQC Euclidiano e UQVL-KA Geodésico), o hiperparâmetro `b_neighbors` (definido como $5$) permanece estritamente fixo e uniforme, dispensando a necessidade de buscas em grade (*grid search*) individuais para este parâmetro.

---

## 3. Formulário Algébrico e Circuito Quântico

### 3.1. Pré-Processamento dos Dados
Dado um conjunto de dados $X = \{x_1, x_2, \dots, x_N\}$ com $x_i \in \mathbb{R}^{D_{dim}}$:
1. **Redução de Dimensionalidade (PCA)**: Se $D_{dim} > n\_qubits$, os dados são projetados via PCA para $n\_qubits$ componentes principais.
2. **Dimensionamento Angular**: As coordenadas são escaladas para o intervalo $[0, \pi]$ utilizando `MinMaxScaler`:
   $$ x_{i, d} \leftarrow \pi \cdot \frac{x_{i, d} - \min(X_d)}{\max(X_d) - \min(X_d)} $$

### 3.2. Quantum Feature Map e Ansatz Parametrizado
O circuito quântico variacional $U(\theta, x)$ codifica os dados clássicos $x$ no espaço de Hilbert $\mathcal{H}$ de $n\_qubits$ qubits a partir do estado fundamental $|0\rangle^{\otimes n}$.

O circuito é estruturado em $L$ camadas sequenciais:
- **Camada de Rotação de Qubit Único**:
  - Ângulos de rotação parametrizados como funções lineares dos atributos:
    $$ \phi_{RY} = w_{i,0} \cdot x_i + w_{i,1}, \quad \phi_{RZ} = w_{i,2} \cdot x_i $$
  - Aplicação dos operadores unitários $R_Z(\phi_{RZ}) R_Y(\phi_{RY})$ em cada qubit $i$ (3 parâmetros treináveis por qubit por camada).
- **Camada de Emaranhamento Quântico**:
  - Aplicação de um anel fechado de portas CNOT:
    $$ \prod_{i=0}^{n-1} \text{CNOT}_{i, (i+1) \pmod n} $$

### 3.3. Fidelidade Quântica (Quantum Kernel)
A similaridade quântica entre dois pontos $x_i$ e $x_j$ é definida como a fidelidade de transição de estado no espaço de característica:
$$ K_{\theta}(x_i, x_j) = |\langle \psi(x_i, \theta) | \psi(x_j, \theta) \rangle|^2 = |\langle 0 | U^\dagger(x_j, \theta) U(x_i, \theta) | 0 \rangle|^2 $$
Esta fidelidade é avaliada extraindo a probabilidade do estado $|0\rangle^{\otimes n}$ via PennyLane QNode (`qml.probs`). Por propriedade da fidelidade quântica, $K_\theta(x_i, x_j) \in [0, 1]$ e $K_\theta(x_i, x_i) = 1.0$.

### 3.4. Matrizes de Topologia Clássica
1. **Matriz Indicadora de Vizinhança ($D$)**:
   $$
   D_{ij} = \begin{cases} 
   1.0, & \text{se } x_j \in \mathcal{N}_b(x_i) \text{ e } i \neq j \\ 
   0.0, & \text{caso contrário} 
   \end{cases}
   $$
2. **Matriz de Penalidade Euclidiana ($M_{euc}$)**:
   $$ M_{euc, ij} = \|x_i - x_j\|_2^2 = \sum_{d} (x_{id} - x_{jd})^2 $$
3. **Matriz de Penalidade Geodésica ($M_{geo}$)**:
   Construi-se um grafo não-direcionado onde as arestas conectam vizinhos mais próximos com peso igual à distância Euclidiana. A distância geodésica $d_G(x_i, x_j)$ é o caminho mínimo calculado via algoritmo de Dijkstra.
   $$ M_{geo, ij} = [d_G(x_i, x_j)]^2 $$
   *(Para subgrafos desconectados com $d_G = \infty$, o valor é atribuído como $2 \times \max(d_{G, finito})$).*
4. **Matriz de Penalidade Escalada**:
   $$ M^{scaled}_{ij} = \frac{M_{ij}}{\max(M) + 1e-8} $$

### 3.5. Função de Custo UMKL e Otimização
1. **Matriz de Transição Local (Normalização LLE)**:
   A matriz de afinidade quântica mascarada $\tilde{K} = K_\theta \odot D$ é normalizada por linha para formar uma matriz estocástica de transição:
   $$ K^{norm}_{ij} = \frac{K_\theta(x_i, x_j) \cdot D_{ij}}{\sum_{k=1}^N K_\theta(x_i, x_k) \cdot D_{ik} + 1e-8} $$
2. **Erro de Reconstrução Local ($J_{rec}$)**:
   Inspirado no *Locally Linear Embedding* (LLE), mede a capacidade da matriz de kernel de reconstruir cada ponto a partir da combinação convexa de seus $b$ vizinhos:
   $$ R_i = x_i - \sum_{j=1}^N K^{norm}_{ij} x_j, \quad J_{rec}(\theta) = \frac{1}{N} \sum_{i=1}^N \| R_i \|_2^2 $$
3. **Penalidade de Distorção Global ($J_{dist}$)**:
   Evita o colapso trivial do circuito forçando a fidelidade a zero para pontos geograficamente distantes na matriz $M$:
   $$ J_{dist}(\theta) = \gamma \cdot \frac{1}{N^2} \sum_{i=1}^N \sum_{j=1}^N K_\theta(x_i, x_j) \cdot M^{scaled}_{ij} $$
4. **Função de Custo Total**:
   $$ J_{total}(\theta) = J_{rec}(\theta) + J_{dist}(\theta) $$
   A minimização de $J_{total}(\theta)$ é realizada via algoritmo Adam (backpropagation com PennyLane interface PyTorch).

---

## 4. Detalhamento Algorítmico Completo (Treinamento + Cluster Assignment)

### Algoritmo 1: UKML Clássico Original (Zhuang, Tsang & Hoi, ACML 2011)
```text
Entrada: Matriz de dados X (N x D), número de clusters k, vizinhos b=5, gamma_dist=0.1, lambda_reg=0.01, épocas, taxa de aprendizado η
Saída: Rótulos de cluster preditos y_hat, Matriz de Kernel Otimizada K_opt

1. Calcular Matriz de Distância Euclidiana Quadrática: M_euc_{ij} = ||x_i - x_j||^2
2. Calcular Matriz Indicadora de Vizinhança D (b-NN)
3. Construir dicionário de M=13 matrizes de kernel RBF base:
   K_m(x_i, x_j) = exp(-gamma_m * M_euc_{ij}), para gamma_m in [2^-6, ..., 2^6]
4. Inicializar logits de pesos de kernel z = [0.0, ..., 0.0] (tamanho M)
5. Para época = 1 até Épocas do:
   a. Calcular pesos no simplex: mu = Softmax(z)
   b. Construir kernel combinado: K_mu = sum_{m=1}^M mu_m * K_m
   c. Mascarar vizinhança: K_masked = K_mu * D
   d. Calcular erro de reconstrução: R = X - (K_masked * X)
   e. Calcular perdas:
      J_rec = 0.5 * sum(R^2)
      J_dist = gamma_dist * sum(K_mu * M_euc)
      J_reg = 0.5 * lambda_reg * sum(mu^2)
      J_total = J_rec + J_dist + J_reg
   f. Calcular gradiente dJ/dK = - (R * X^T) * D + gamma_dist * M_euc
   g. Calcular gradiente grad_mu_m = sum(dJ/dK * K_m) + lambda_reg * mu_m
   h. Atualizar logits z via gradiente no simplex:
      grad_z = mu * grad_mu - mu * sum(mu * grad_mu)
      z = z - η * grad_z
6. Extrair Kernel Otimizado: K_opt = sum_{m=1}^M mu_m^* * K_m
7. Executar Spectral Clustering(n_clusters=k, affinity='precomputed') sobre K_opt
8. Retornar rótulos y_hat e K_opt
```

### Algoritmo 2: UKML Quântico Euclidiano (Proposta 1 — VQC Euclidiano)
```text
Entrada: Matriz de dados X, qubits n, camadas L, vizinhos b=5, gamma, épocas, taxa de aprendizado η
Saída: Rótulos de cluster preditos y_hat, Matriz de Kernel Quântico Otimizada K_opt

1. Se dimensão(X) > n: Reduzir X para n componentes via PCA
2. Normalizar X para o intervalo [0, π] via MinMaxScaler
3. Calcular Matriz Euclidiana Quadrática: M_euc_{ij} = ||x_i - x_j||^2
4. Normalizar penalidade: M_scaled = M_euc / max(M_euc)
5. Matriz Indicadora de Vizinhança D (b-NN)
6. Inicializar pesos quânticos θ ~ N(0, 0.01) com formato (L, n, P)
7. Para época = 1 até Épocas do:
   a. Avaliar circuito VQC em todos os pares (i, j) para gerar K_θ:
      K_θ(x_i, x_j) = |<0| U^†(x_j, θ) U(x_i, θ) |0>|^2
   b. Mascarar e normalizar por linha: K_masked = K_θ * D; K_norm = K_masked / row_sums(K_masked)
   c. Calcular Erro de Reconstrução LLE: R = X - K_norm * X; J_rec = mean(R^2)
   d. Calcular Distorção Global: J_dist = gamma * mean(K_θ * M_scaled)
   e. J_total = J_rec + J_dist
   f. Atualizar pesos θ via otimizador Adam: θ <- Adam(θ, ∇_θ J_total, η)
8. Extrair Kernel Quântico Otimizado: K_opt = K_θ^*
9. Executar Spectral Clustering(n_clusters=k, affinity='precomputed') sobre K_opt
10. Retornar rótulos y_hat e K_opt
```

### Algoritmo 3: UQVL-KA Quântico Geodésico (Proposta 2 — Manifold Adaptive VQC)
```text
Entrada: Matriz de dados X, qubits n, camadas L, vizinhos b=5, gamma, épocas, taxa de aprendizado η
Saída: Rótulos de cluster preditos y_hat, Matriz de Kernel Quântico Otimizada K_opt

1. Se dimensão(X) > n: Reduzir X para n componentes via PCA
2. Normalizar X para o intervalo [0, π] via MinMaxScaler
3. Construir Grafo k-NN com pesos = distâncias Euclidianas entre vizinhos
4. Calcular caminhos mínimos d_G(x_i, x_j) via algoritmo de Dijkstra
5. Tratar infinitos: Se d_G tem inf, d_G[inf] = max(d_G_finito) * 2.0
6. Matriz Geodésica Quadrática: M_geo_{ij} = [d_G(x_i, x_j)]^2
7. Normalizar penalidade geodésica: M_scaled = M_geo / max(M_geo)
8. Matriz Indicadora de Vizinhança D (b-NN)
9. Inicializar pesos quânticos θ ~ N(0, 0.01) com formato (L, n, P)
10. Para época = 1 até Épocas do:
    a. Avaliar circuito VQC em todos os pares (i, j) para gerar K_θ:
       K_θ(x_i, x_j) = |<0| U^†(x_j, θ) U(x_i, θ) |0>|^2
    b. Mascarar e normalizar por linha: K_masked = K_θ * D; K_norm = K_masked / row_sums(K_masked)
    c. Calcular Erro de Reconstrução LLE: R = X - K_norm * X; J_rec = mean(R^2)
    d. Calcular Distorção Geodésica Global: J_dist = gamma * mean(K_θ * M_scaled)
    e. J_total = J_rec + J_dist
    f. Atualizar pesos θ via otimizador Adam: θ <- Adam(θ, ∇_θ J_total, η)
11. Extrair Kernel Quântico Otimizado: K_opt = K_θ^*
12. Executar Spectral Clustering(n_clusters=k, affinity='precomputed') sobre K_opt
13. Retornar rótulos y_hat e K_opt
```

---

## 4.1. Modelos Avaliados e Protocolo Não-Supervisionado Estrito (Heurísticas de Literatura)

Para eliminar qualquer viés de otimização guiada por oráculo de rótulos (*label leakage* decorrente de Grid Search selecionado por ARI), o benchmark adota um **protocolo estritamente não-supervisionado**, parametrizando todos os **7 modelos avaliados** por meio de regras e heurísticas canônicas da literatura científica:

1. **UQKL-Geo (`uqvl_ka_geodesic`, Proposta Quântica Geodésica Adaptativa a Variedades):**
   - Circuito variacional VQC otimizando a perda contínua com métrica geodésica quadrática $M_{geo}$ calculada via Dijkstra sobre o grafo $k$-NN ($k=5$).
   - **Parâmetro Fixo a Priori:** $\gamma = 10.0$ rígido e agnóstico para todos os 16 datasets. A análise de sensibilidade empírica demonstrou que a resposta do UQKL-Geo é assintoticamente estável para $\gamma \ge 1.0$, tornando o modelo autossuficiente e dispensando buscas por rótulos.
2. **UQKL-Euc (`quantum_euclidean`, Proposta Quântica Euclidiana):**
   - Circuito variacional VQC otimizando a perda contínua com penalidade Euclidiana quadrática $M_{euc}$.
   - **Parâmetro Fixo a Priori:** $\gamma = 10.0$ fixado sob simetria paramétrica com o modelo geodésico.
3. **UMKL Clássico (`ukml_classical`, Zhuang et al., 2011):**
   - Aprendizado de combinação convexa de $M=13$ kernels RBF base via gradiente projetado no simplex sob perda dual.
   - **Parâmetro Fixo a Priori:** $\gamma = 10.0$ fixado conforme a formulação original dual padronizada.
4. **Kernel K-Means (`kernel_kmeans`):**
   - Mapeamento não-linear para o espaço induzido pelo kernel Gaussiano RBF $K(x_i, x_j) = \exp(-\gamma \|x_i - x_j\|_2^2)$ seguido por K-Means padrão (`n_init=10`).
   - **Heurística da Mediana (Median Heuristic):** A largura do kernel é calculada diretamente da distribuição geométrica dos pares: $\sigma = \text{mediana}(\|x_i - x_j\|_2)$ e $\gamma = \frac{1}{2\sigma^2}$. Padrão canônico na literatura de métodos de kernel para definição de RBF sem supervisão.
5. **Spectral Clustering RBF (`spectral_rbf`):**
   - Agrupamento espectral sobre kernel Gaussiano de base radial (`affinity='rbf'`).
   - **Heurística da Mediana:** $\gamma = \frac{1}{2\sigma^2}$ com $\sigma = \text{mediana}(\|x_i - x_j\|_2)$ idêntico ao Kernel K-Means.
6. **Spectral Clustering KNN (`spectral_knn`):**
   - Agrupamento espectral sobre grafo de conectividade de vizinhos mais próximos (`affinity='nearest_neighbors'`).
   - **Vizinhança Topológica Fixa:** $k = b_{\text{neighbors}} = 5$, assegurando isomórfica equivalência estrutural com o esqueleto de vizinhança utilizado na matriz $D$ e no grafo geodésico dos modelos quânticos e UMKL.
7. **DBSCAN Clássico (`dbscan`):**
   - Agrupamento espacial baseado em densidade (`min_samples=3`).
   - **Método do Cotovelo (Knee/Elbow Method):** O raio $\epsilon$ é estimado de forma 100% não-supervisionada através do ponto de curvatura máxima (joelho/cotovelo) na curva de distâncias ordenadas do $5^o$ vizinho mais próximo ($k=5$).

---

## 5. Especificação de Datasets e Hiperparâmetros

### 5.1. Datasets Suportados
O repositório disponibiliza suporte a 16 conjuntos de dados padronizados (6 sintéticos e 10 reais):

| Dataset | Tipo | Tamanho ($N$) | Dimensão Nativa | Qubits ($n$) | Clusters ($k$) | PCA | Parâmetros Específicos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `moons` | Sintético | 200 | 2D | 2 | 2 | Não | noise = 0.05 |
| `circles` | Sintético | 200 | 2D | 2 | 2 | Não | noise = 0.05, factor = 0.5 |
| `three_circles`| Sintético | 200 | 2D | 2 | 3 | Não | noise = 0.05, 3 anéis concêntricos |
| `pinwheel_2d` | Sintético | 200 | 2D | 3 | 3 | Não | arms = 3, rad = 2.0, rate = 0.25 |
| `blobs` | Sintético | 200 | 2D | 2 | 3 | Não | std = 1.0, 3 clusters Gaussianos |
| `varied` | Sintético | 200 | 2D | 3 | 3 | Não | stds = [1.0, 2.5, 0.5] |
| `iris` | Real | 150 | 4D | 4 | 3 | Não | 4 atributos nativos |
| `wine` | Real | 178 | 13D | 4 | 3 | Sim | Projetado de 13D para 4D (4 qubits) |
| `breast_cancer`| Real | 200 | 30D | 4 | 2 | Sim | Projetado de 30D para 4D (4 qubits) |
| `digits` | Real | 200 | 64D | 4 | 10 | Sim | Projetado de 64D para 4D (4 qubits) |
| `sonar` | Real | 208 | 60D | 4 | 2 | Sim | OpenML version 1 |
| `vehicle` | Real | 300 | 18D | 4 | 4 | Sim | OpenML version 1 |
| `glass` | Real | 214 | 9D | 4 | 6 | Sim | OpenML version 1 |
| `ecoli` | Real | 300 | 7D | 4 | 8 | Sim | OpenML version 1 |
| `ionosphere` | Real | 300 | 34D | 4 | 2 | Sim | OpenML version 1 |
| `parkinsons` | Real | 195 | 22D | 4 | 2 | Sim | OpenML version 1 |

### 5.2. Tabela de Hiperparâmetros Globais (conforme `config.json`)
| Hiperparâmetro | Variável no Código | Valor Padrão | Descrição |
| :--- | :--- | :---: | :--- |
| **Rodadas Independentes** | `n_runs` | `30` | Número de execuções com seeds distintas ($1 \dots 30$) |
| **Amostras por Dataset** | `n_samples` | `200` | Quantidade de pontos amostrados |
| **Épocas de Treino** | `epochs` | `200` | Número de iterações de otimização dos pesos quânticos |
| **Camadas do Circuito** | `layers` | `10` | Profundidade $L$ do circuito VQC |
| **Grade de Gammas** | `gammas` | `[10.0]` | Fator de penalidade de distorção global $\gamma$ (padrão a priori) |
| **Vizinhos k-NN** | `b_neighbors` | `5` | Número de vizinhos mais próximos para a matriz $D$ |
| **Taxa de Aprendizado** | `learning_rate` | `0.05` | Learning rate do otimizador PyTorch Adam |
| **Weight Decay** | `weight_decay` | `0.01` | Regularização $L_2$ dos pesos $\theta$ |
| **Early Stopping** | `use_early_stopping` | `True` | Ativa a interrupção antecipada |
| **Paciência** | `patience` | `25` | Épocas sem melhoria antes de interromper |
| **Melhoria Mínima** | `min_delta` | `0.0001` | Limiar mínimo de variação da perda $J_{total}$ |

---

## 6. Protocolo Rigoroso de Validação Estatística (Sem Treino/Teste)

Em tarefas de aprendizado não-supervisionado/transdutivo, a validação é conduzida através de $N=30$ execuções monte carlo independentes com sementes pseudo-aleatórias distintas ($42 \dots 42+N-1$).

> [!IMPORTANT]
> **Protocolo Estritamente Não-Supervisionado a Priori (Sem Oráculo de Rótulos / Sem Grid Search Guiado):**
> Para eliminar completamente o *data leakage* de rótulos via Grid Search orientado a ARI:
> 1. Os modelos quânticos (`uqvl_ka_geodesic` e `quantum_euclidean`) e o UMKL têm seu hiperparâmetro de penalidade fixado rigidamente em $\gamma = 10.0$ a priori para todos os 16 datasets (respaldado pela Seção 5.6 do artigo, que comprova estabilidade da paisagem para $\gamma \ge 1.0$).
> 2. Os modelos de kernel clássico (`kernel_kmeans` e `spectral_rbf`) utilizam a Heurística da Mediana ($\gamma = 1 / (2\sigma^2)$ com $\sigma = \text{mediana}(\|x_i - x_j\|)$).
> 3. O `dbscan` utiliza o Método do Cotovelo (Knee Method) na curva de distâncias $k$-NN ($k=5$).
> 4. O `spectral_knn` utiliza $k = b_{\text{neighbors}} = 5$ fixo.
> A avaliação estatística calcula a **MÉDIA e DESVIO PADRÃO ($\mu \pm \sigma$) AO LONGO DE TODAS AS 30 RODADAS INDEPENDENTES** ($N=30$) sob essas configurações 100% não-supervisionadas.

### Pilar 1: Medidas de Tendência Central e Dispersão
Para cada combinação de modelo, dataset e métrica:
- **Média ($\mu$)** e **Desvio Padrão ($\sigma$)**.
- **Erro Padrão da Média (SEM)**: $\text{SEM} = \frac{\sigma}{\sqrt{N}}$.
- **Intervalo de Confiança a 95% ($IC_{95\%}$)**: $\mu \pm 1.96 \cdot \text{SEM}$.

### Pilar 2: Testes de Hipótese para Significância Estatística
Para verificar se a melhoria das propostas quânticas em relação aos baselines é estatisticamente significante:
1. **Teste de Normalidade (Shapiro-Wilk)**:
   Avalia a normalidade da distribuição das diferenças de pares $D_r = \text{Score}_{Quântico, r} - \text{Score}_{Baseline, r}$ para $r=1 \dots N$.
2. **Seleção do Teste Estatístico**:
   - Se $p_{shapiro} > 0.05$: Executa o **Paired Student's t-test**.
   - Se $p_{shapiro} \le 0.05$: Executa o **Wilcoxon Signed-Rank Test** (não-paramétrico).
3. **Escala de Significância**:
   - $p < 0.001 \rightarrow \text{*** (Altamente Significativo)}$
   - $p < 0.01 \rightarrow \text{** (Muito Significativo)}$
   - $p < 0.05 \rightarrow \text{* (Significativo)}$
   - $p \ge 0.05 \rightarrow \text{ns (Não Significativo)}$

### Pilar 3: Perspectiva Dupla de Métricas
- **Métricas Externas (Comparações com Rótulos Reais)**:
  - **Adjusted Rand Index (ARI)**: Avalia a concordância de pares de pontos ajustada pelo acaso. Varia em $[-1, 1]$.
  - **Normalized Mutual Information (NMI)**: Mede a informação mútua compartilhada entre as partições. Varia em $[0, 1]$.
- **Métricas Internas (Geometria do Espaço de Kernel Sem Rótulos)**:
  - **Silhouette Score**: Avalia a coesão interna em relação à separação inter-cluster. Varia em $[-1, 1]$.
  - **Davies-Bouldin Index (DB)**: Razão da soma da dispersão intra-cluster pela distância dos centroides. Quanto menor, melhor.
  - **Calinski-Harabasz Index (CH)**: Critério da razão de variância. Quanto maior, mais compactos e separados são os agrupamentos.

### Pilar 4: Quebra por Categoria Geométrica (*Manifolds* vs. Reais)
- **Desempenho em Manifolds Complexos**: Avaliação focada na capacidade do UQVL-KA Geodésico em separar estruturas não-convexas (`moons`, `circles`, `pinwheel_2d`).
- **Desempenho em Datasets Reais**: Avaliação do comportamento do VQC Euclidiano e Geodésico após redução de dimensionalidade por PCA (`wine`, `breast_cancer`, `digits`).

### Pilar 5: Curvas de Sensibilidade ao Hiperparâmetro $\gamma$
Gráficos de linha apresentando a Média $\pm$ Desvio Padrão do ARI no eixo Y contra a escala logarítmica do hiperparâmetro de distorção global $\gamma \in [0.001, 0.01, 0.1, 1.0]$ no eixo X. Nos boxplots comparativos, os gammas são isolados pelo melhor $\gamma$ de cada modelo para evitar variância artificial introduzida por gammas sub-ótimos.

### Pilar 6: Teste de Friedman e Correção de Iman-Davenport ($F_F$)
Para ranquear os algoritmos em múltiplos conjuntos de dados, o teste de **Friedman** tradicional ($\chi_F^2$) é aprimorado aplicando a **Correção de Iman-Davenport ($F_F$)**:
$$ F_F = \frac{(N - 1) \chi_F^2}{N(K - 1) - \chi_F^2} $$
A estatística $F_F$ segue uma distribuição $F$ (Snedecor) com graus de liberdade $dof_1 = K - 1$ e $dof_2 = (K - 1)(N - 1)$, sendo significativamente menos conservadora e mais precisa do que o teste de Friedman convencional em estudos comparativos de Machine Learning.

---

## 7. Como Executar os Experimentos

### 7.1. Instalação e Requisitos
Este projeto utiliza o gerenciador de ambientes e dependências [`uv`](https://github.com/astral-sh/uv) (Python 3.12).

```bash
# Sincronizar dependências do projeto
uv sync
```

### 7.2. Execução do Benchmark Estatístico Principal
O ponto de entrada principal é o arquivo `main.py` (ou `run_statistical_benchmark.py`):

```bash
# Execução padrão (10 rodadas em todos os 8 datasets)
uv run python main.py --n-runs 10 --epochs 100 --layers 10

# Execução em datasets específicos com grade de gammas personalizada
uv run python main.py --datasets moons circles iris --n-runs 30 --gammas 0.01 0.1 1.0

# Execução mostrando o progresso interno das épocas quânticas
uv run python main.py --datasets moons --n-runs 5 --verbose-quantum
```

### 7.3. Execução dos Testes de Unidade
Para validar o funcionamento dos data loaders, matrizes de distância e módulo quântico:

```bash
uv run python -m unittest discover tests
```

---

## 8. Estrutura de Diretórios de Saída (`results/`)

Após a execução do benchmark, os resultados são salvos de forma organizada:

```text
results/statistical_benchmark/
├── kernels/               # Matrizes K_opt em formato comprimido .npz (para todas as rodadas)
├── plots/                 # Painéis comparativos 2D/3D, curvas de sensibilidade a gamma, boxplots e Nemenyi CD diagram
├── raw_data/              # Bases de dados CSV:
│   ├── runs_metrics_raw.csv                # Histórico com todas as execuções e gammas avaliados
│   └── runs_metrics_unsupervised.csv       # Tabela canônica não-supervisionada (16 datasets x 30 seeds x 7 modelos = 3.360 registros)
└── reports/               # Resumos estatísticos (statistical_summary.csv, hypothesis_tests.csv e statistical_report.md)
```
