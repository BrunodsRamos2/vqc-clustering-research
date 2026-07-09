# Formulação Algébrica: UMKL com Kernel Quântico Parametrizado

Este documento detalha o formalismo matemático empregado no notebook de Unsupervised Multiple Kernel Learning (UMKL) impulsionado por um Circuito Quântico Variacional (VQC). O objetivo da arquitetura é aprender um Kernel Quântico $K_{\theta}$ que preserve a variedade (Manifold) local dos dados (através do erro de reconstrução do LLE) enquanto afasta instâncias não-correlacionadas (através da penalidade de distância geodésica).

---

## 1. Mapeamento de Atributos Quânticos (Quantum Feature Map)

Dado um conjunto de dados clássico $X = \{\mathbf{x}_1, \dots, \mathbf{x}_N\}$ com $\mathbf{x}_i \in \mathbb{R}^d$, o primeiro passo é codificar os vetores clássicos em estados quânticos em um espaço de Hilbert $\mathcal{H}$. 

Seja o estado inicial do sistema de $n$ qubits definido como $|0\rangle^{\otimes n}$. Aplicamos um circuito quântico parametrizado $U(\theta, \mathbf{x})$, também chamado de *Ansatz*, que depende simultaneamente dos dados $\mathbf{x}$ (Data Encoding) e dos pesos treináveis $\theta$.

O estado quântico resultante é:
$$ | \psi(\mathbf{x}, \theta) \rangle = U(\theta, \mathbf{x}) | 0 \rangle^{\otimes n} $$

No nosso modelo, o circuito é composto por $L$ camadas. Em cada camada, aplicamos rotações locais cujos ângulos são funções lineares dos atributos (ex: $w_0 x + w_1$), seguidas por portas de emaranhamento (CNOTs) para gerar a correlação entre os qubits.

---

## 2. O Kernel Quântico (Fidelidade)

A métrica de similaridade entre duas amostras $\mathbf{x}_i$ e $\mathbf{x}_j$ é avaliada no espaço de características quântico através do produto interno ao quadrado entre seus respectivos estados. Essa métrica é conhecida como **Fidelidade de Transição**:

$$ K_{\theta}(\mathbf{x}_i, \mathbf{x}_j) = |\langle \psi(\mathbf{x}_i, \theta) | \psi(\mathbf{x}_j, \theta) \rangle|^2 $$

Essa função atua como a matriz de Kernel base do nosso algoritmo UMKL, com a propriedade fundamental de que $K_{\theta}(\mathbf{x}_i, \mathbf{x}_j) \in [0, 1]$.

---

## 3. Matrizes de Topologia Clássica

Para guiar o aprendizado do Kernel Quântico, extraímos dois componentes estruturais do espaço Euclideano original (ou do espaço da variedade subjacente).

### 3.1. Matriz Indicadora de Vizinhança ($D$)
Construímos uma matriz binária indicadora baseada nos $B$ vizinhos mais próximos ($k$-NN) de cada amostra.
$$
D_{i,j} = 
\begin{cases} 
1, & \text{se } \mathbf{x}_j \in \mathcal{N}_B(\mathbf{x}_i) \\ 
0, & \text{caso contrário}
\end{cases}
$$

### 3.2. Matriz de Distância Geodésica ($M$)
Para evitar atalhos euclidianos fora do *Manifold* (como o vazio entre dois círculos concêntricos ou luas), construímos um grafo não-direcionado ponderado onde apenas os $B$ vizinhos são conectados. O peso das arestas é a distância euclidiana.

A distância geodésica $D_{geo}(\mathbf{x}_i, \mathbf{x}_j)$ é a soma dos pesos do caminho mais curto no grafo que conecta $\mathbf{x}_i$ a $\mathbf{x}_j$. A nossa matriz de penalidade $M$ é definida pelo quadrado dessa distância:

$$M_{i,j} = \left[ D_{geo}(\mathbf{x}_i, \mathbf{x}_j) \right]^2$$

*(Nota: Caminhos inexistentes são penalizados com o dobro da maior distância geodésica mensurável no dataset).*

---

## 4. Função de Custo UMKL

O treinamento da rede quântica consiste em encontrar os parâmetros ótimos $\theta^*$ que minimizam a função de custo $J(\theta)$, que é dividida em dois termos antagônicos: O Erro de Reconstrução ($J_{rec}$) e a Distorção Global ($J_{dist}$).

### 4.1. Normalização dos Pesos Locais
Utilizando apenas as fidelidades quânticas dos vizinhos válidos (filtrados por $D$), calculamos uma matriz de afinidade linha-estocástica $\tilde{K}$:

$$ \tilde{K}_{i,j} = \frac{K_{\theta}(\mathbf{x}_i, \mathbf{x}_j) D_{i,j}}{\sum_{k=1}^N K_{\theta}(\mathbf{x}_i, \mathbf{x}_k) D_{i,k} + \epsilon} $$

### 4.2. Erro de Reconstrução Local ($J_{rec}$)
Inspirado no *Locally Linear Embedding* (LLE), queremos que a representação de cada ponto possa ser expressa como uma combinação convexa dos seus vizinhos mais próximos, usando as fidelidades quânticas normalizadas $\tilde{K}_{i,j}$ como pesos:

$$ \mathbf{R}_i = \mathbf{x}_i - \sum_{j=1}^N \tilde{K}_{i,j} \mathbf{x}_j $$
$$ J_{rec} = \frac{1}{N} \sum_{i=1}^N \| \mathbf{R}_i \|_2^2 $$

### 4.3. Penalização de Distorção Global ($J_{dist}$)
Para evitar que o circuito colapse mapeando todos os pontos para a mesma região (o que minimizaria $J_{rec}$ trivialmente), aplicamos uma penalidade severa caso o Kernel Quântico tente dar alta fidelidade para pontos que estão muito distantes no Manifold (mensurado por $M$).

$$ J_{dist} = \gamma \left( \frac{1}{N^2} \sum_{i=1}^N \sum_{j=1}^N K_{\theta}(\mathbf{x}_i, \mathbf{x}_j) M_{i,j} \right) $$
onde $\gamma$ é o hiperparâmetro de regularização.

### 4.4. Otimização Final
A função de custo total a ser minimizada via backpropagation/parameter-shift é:

$$ J(\theta) = J_{rec} + J_{dist} $$
$$ \theta^* = \arg\min_{\theta} J(\theta) $$

---

## 5. Sparsificação e Spectral Clustering

Após a convergência do circuito quântico, obtemos a matriz de Kernel otimizada $K_{\theta^*}$. Para garantir o agrupamento robusto de estruturas não-convexas, criamos uma matriz de afinidade esparsa ($K_{sparse}$), onde forçamos a zero qualquer fidelidade que não pertença aos $K_{cut}$ maiores valores de cada linha.

$$
(K_{sparse})_{i,j} = 
\begin{cases} 
K_{\theta^*}(\mathbf{x}_i, \mathbf{x}_j), & \text{se } \mathbf{x}_j \text{ estiver no Top-}K_{cut} \text{ de } \mathbf{x}_i \\ 
0, & \text{caso contrário}
\end{cases}
$$

A matriz resultante é simetrizada e finalmente fornecida ao algoritmo de **Spectral Clustering** (Cortes Normalizados em Grafo) para extrair as classificações finais dos agrupamentos.
