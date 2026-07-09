# Unsupervised Multiple Kernel Learning (UMKL)
## com Circuito Quântico Variacional (VQC)
**Aprendendo a Melhor Métrica para Clustering Quântico**

---

# 1. A Grande Ideia (O Problema)

- **Limitação Clássica:** Algoritmos de clustering como *K-Means* e *Spectral Clustering* falham frequentemente em dados com geometria complexa (ex: luas ou círculos concêntricos) ao usarem métricas de distância fixas (como a Euclidiana).
- **A Proposta (UMKL Quântico):** 
  - **Não** usar uma métrica de similaridade fixa.
  - Usar um **Computador Quântico** para aprender a melhor métrica possível de forma 100% não-supervisionada, descobrindo a geometria e topologia oculta dos dados.

---

# 2. Visão Geral do Fluxo (Pipeline)

```mermaid
graph TD
    A[Dataset Clássico X] --> B(Matrizes Topológicas: D e M)
    A --> C(VQC: Mapeamento Quântico)
    C -->|Fidelidade Quântica| D{Função de Custo}
    B -->|Guia Estrutural| D
    D -->|Backpropagation / Ajuste de Pesos| C
    D -->|Convergência| E[Matriz de Kernel Otimizada]
    E --> F[Spectral Clustering]
    E --> G[Treinamento SVM]
    F --> H((Clusters Finais))
    G --> I((Mapa de Decisão))
```

---

# 3. O Mapeamento Quântico (Quantum Feature Map)

Para levar os dados ao "mundo quântico", codificamos vetores clássicos em estados de um espaço de Hilbert $\mathcal{H}$.

- **Dataset Clássico:** $X = \{\mathbf{x}_1, \dots, \mathbf{x}_N\}$
- **Ansatz (Circuito Parametrizado):** $U(\theta, \mathbf{x})$ aplica rotações cujos ângulos dependem dos dados e de pesos treináveis $\theta$.
- **Estado Resultante:** 
  $$ | \psi(\mathbf{x}, \theta) \rangle = U(\theta, \mathbf{x}) | 0 \rangle^{\otimes n} $$
- **Intuição:** O circuito "estica e dobra" os dados hiperdimensionalmente.

---

# 4. O Kernel Quântico (Fidelidade)

A similaridade entre dois pontos é medida perguntando: *"Quão parecido é o estado quântico de A com o de B?"*

Essa métrica é a **Fidelidade de Transição**:

$$ K_{\theta}(\mathbf{x}_i, \mathbf{x}_j) = |\langle \psi(\mathbf{x}_i, \theta) | \psi(\mathbf{x}_j, \theta) \rangle|^2 $$

- **$1.0$**: Estados colidiram (máxima similaridade).
- **$0.0$**: Estados ortogonais (totalmente diferentes).

---

# 5. Matrizes de Topologia Clássica (O Esqueleto)

Antes do circuito ser ativado, extraímos o "esqueleto" original dos dados clássicos:

1. **Matriz de Vizinhança ($D$):** Identifica os vizinhos mais próximos ($k$-NN). 
   - $D_{i,j} = 1$ se $\mathbf{x}_j$ é vizinho de $\mathbf{x}_i$, caso contrário $0$.
2. **Matriz de Distância Geodésica ($M$):** Mede a distância andando *apenas* pelos vizinhos, contornando a forma (o *manifold*).
   - $$M_{i,j} = \left[ D_{geo}(\mathbf{x}_i, \mathbf{x}_j) \right]^2$$
   - **Objetivo:** Evitar "atalhos euclidianos" sobre o vazio (ex: buraco entre duas luas).

---

# 6. Função de Custo UMKL: Erro de Reconstrução ($J_{rec}$)

**Regra 1: Preservar a geometria local (LLE).**
O ponto original deve poder ser recriado por uma média ponderada das posições de seus vizinhos.

- Calculamos uma afinidade normalizada: $\tilde{K}_{i,j}$
- O Erro (Resíduo):
  $$ \mathbf{R}_i = \mathbf{x}_i - \sum_{j=1}^N \tilde{K}_{i,j} \mathbf{x}_j $$
- **Custo de Reconstrução:**
  $$ J_{rec} = \frac{1}{N} \sum_{i=1}^N \| \mathbf{R}_i \|_2^2 $$

---

# 7. Função de Custo UMKL: Distorção Global ($J_{dist}$)

**Regra 2: Afastar o que não é correlacionado.**
O circuito é duramente penalizado se atribuir alta similaridade (fidelidade quântica) a pontos que estão longe no *manifold* clássico (alta distância geodésica $M$).

- **Penalidade de Distorção Global:**
  $$ J_{dist} = \gamma \left( \frac{1}{N^2} \sum_{i=1}^N \sum_{j=1}^N K_{\theta}(\mathbf{x}_i, \mathbf{x}_j) M_{i,j} \right) $$

**Otimização Final:** $\theta^* = \arg\min_{\theta} (J_{rec} + J_{dist})$

---

# 8. O Agrupamento Final (Spectral Clustering)

Após o treinamento, o circuito gera uma **Matriz de Kernel Otimizada**. 

- **Sparsificação ($K_{sparse}$):** Cortamos conexões fracas mantendo apenas os $K_{cut}$ maiores valores de fidelidade, aniquilando qualquer sobreposição através de "vazios".
- **Spectral Clustering:** Atua como uma guilhotina no grafo resultante. Como os dados já foram perfeitamente separados no espaço quântico, o algoritmo não faz esforço para encontrar o corte perfeito.

---

# 9. Generalização e Classificação (SVM)

- O *Spectral Clustering* é excelente para agrupar o que já existe, mas não prevê onde cairão novos pontos futuros.
- **Solução:** Utilizamos a Matriz de Kernel Quântica treinada para alimentar uma **Máquina de Vetores de Suporte (SVM)**.
- O SVM "decora" a fronteira complexa desenhada pelo circuito quântico, permitindo a inferência perfeita e a geração de heatmaps de decisão de alta precisão.

---

# Resumo e Conclusões

- O **VQC (Circuito Quântico Variacional)** atua como uma poderosa lente de aumento ajustável.
- **Vantagem Principal:** O modelo aproveita a expressividade não-linear quântica para *afastar* pontos distintos e *preservar* a vizinhança sem depender de rótulos (aprendizado não-supervisionado).
- O espaço de características se torna ideal, facilitando enormemente o trabalho do classificador/clusterizador clássico nas etapas finais.
