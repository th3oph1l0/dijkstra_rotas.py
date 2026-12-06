# 🗺️ Grafos e Algoritmos Clássicos: Otimização de Rotas com Dijkstra

Projeto desenvolvido para a disciplina de **Complexidade de Algoritmos e Estrutura de Dados** do curso de **Engenharia de Software**.

O objetivo deste trabalho é aplicar os conceitos fundamentais da Teoria dos Grafos na resolução de um problema prático de roteamento e logística, implementando o **Algoritmo de Dijkstra** para cálculo de caminho mínimo.

---

## 📋 Sobre o Projeto

O sistema modela uma malha viária de entregas urbanas utilizando um **Grafo Ponderado e Não Direcionado**:
- **Vértices ($V$):** Representam os pontos de entrega ou bairros.
- **Arestas ($E$):** Representam as vias de ligação entre os pontos, ponderadas pela distância em quilômetros ($\text{km}$).

### Estrutura de Dados Escolhida
Para representar o grafo na memória, optou-se pela **Lista de Adjacência** (implementada por meio de dicionários e listas em Python). Em mapas reais (grafos esparsos, onde cada ponto se conecta apenas a alguns vizinhos), a Lista de Adjacência evita o desperdício de memória de uma Matriz de Adjacência ($O(V^2)$), reduzindo o consumo espacial para **$O(V + E)$**.

---

## ⚙️ Análise de Complexidade Assintótica

A implementação utiliza uma **Fila de Prioridade (Min-Heap)** através da biblioteca nativa `heapq` do Python:

- **Complexidade de Tempo:** $O((V + E) \log V)$
  - Cada vértice é inserido e removido da fila de prioridade em tempo $O(\log V)$.
  - Cada aresta é avaliada (passo de relaxamento) no máximo uma vez, atualizando a fila em $O(\log V)$.
- **Complexidade de Espaço:** $O(V + E)$
  - Armazenamento da lista de adjacência, dicionário de distâncias mínimas, rastreamento de predecessores e fila de prioridade.

---

## 🚀 Como Executar o Código

### Pré-requisitos
- **Python 3.8+** instalado (não utiliza bibliotecas externas, apenas o módulo padrão `heapq`).

### Passo a passo
1. Clone este repositório:
   ```bash
   git clone [https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git](https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git)
