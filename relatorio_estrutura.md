# Relatorio - Simulador de Rotas Optimas usando Grafos

> Este ficheiro e um rascunho estruturado para transformar o projecto num relatorio final. A entrega formal deve seguir o formato pedido pelo docente: capa, indice, introducao, enquadramento teorico, desenho do sistema, implementacao, resultados, conclusoes, referencias e anexos.

## 1. Capa

- Titulo: Simulador de Rotas Optimas usando Grafos
- Disciplina: Estrutura de Dados e Algoritmos II
- Curso: Engenharia Informatica
- Estudante: [nome]
- Docente: [nome]
- Data: [data]

## 2. Introducao

Explicar que o projecto modela uma rede de cidades de Angola como um grafo ponderado, onde os nos representam cidades, as arestas representam ligacoes rodoviarias e os pesos representam distancias aproximadas. O objectivo e permitir a consulta de rotas de menor custo usando Dijkstra e Floyd-Warshall.

Pontos a incluir:

- Importancia de problemas de caminho minimo em redes reais.
- Justificacao da escolha de cidades de Angola, alinhada ao Tema 2.
- Objectivo principal: construir uma aplicacao funcional com comparacao teorica e experimental dos algoritmos.

## 3. Enquadramento teorico

### 3.1 Grafos

Um grafo e uma estrutura composta por vertices e arestas. No projecto, os vertices sao cidades e as arestas sao estradas. Como as ligacoes sao consideradas nos dois sentidos, o grafo principal e nao dirigido. Como cada ligacao tem uma distancia, trata-se de um grafo ponderado.

Tocar nestes pontos:

- Grafo dirigido: arestas com sentido definido.
- Grafo nao dirigido: arestas podem ser percorridas nos dois sentidos.
- Grafo ponderado: cada aresta possui custo, distancia, tempo ou outro peso.
- Lista de adjacencia: representacao eficiente para grafos esparsos.
- Matriz de adjacencia: representacao tabular util para algoritmos como Floyd-Warshall.

No codigo:

- `grafo.py` usa lista de adjacencia com um dicionario.
- `floyd_warshall.py` cria uma matriz de distancias.

### 3.2 Algoritmo de Dijkstra

Dijkstra resolve o problema de caminhos minimos a partir de uma unica origem em grafos com pesos nao negativos. O algoritmo mantem uma distancia provisoria para cada no e escolhe repetidamente o no com menor distancia conhecida, relaxando as arestas dos seus vizinhos.

No projecto:

- A fila de prioridade e implementada com `heapq`.
- A funcao `dijkstra(grafo, origem)` devolve `distancias` e `anteriores`.
- A funcao `reconstruir_caminho` usa os predecessores para obter a rota final.

Complexidade:

- Com fila de prioridade baseada em heap: `O((V + E) log V)`.
- Memoria: `O(V)` para distancias, predecessores, visitados e fila.

Vantagens:

- Muito eficiente para consultar uma origem especifica.
- Adequado quando o utilizador pede uma rota de uma cidade para outra.

Limitacoes:

- Nao e adequado para pesos negativos.
- Para conhecer todas as rotas entre todos os pares, teria de ser executado varias vezes.

### 3.3 Algoritmo de Floyd-Warshall

Floyd-Warshall resolve o problema dos caminhos minimos entre todos os pares de vertices. Usa programacao dinamica: para cada vertice intermediario `k`, verifica se o caminho `i -> k -> j` melhora a distancia actual entre `i` e `j`.

No projecto:

- A matriz `dist` guarda as distancias minimas.
- A matriz `proximo` permite reconstruir caminhos.
- A funcao `detectar_ciclos_negativos` verifica se algum valor da diagonal da matriz fica menor que zero.

Complexidade:

- Tempo: `O(V^3)`, devido aos tres ciclos aninhados.
- Memoria: `O(V^2)`, por causa das matrizes de distancia e reconstrucao.

Vantagens:

- Calcula todas as distancias entre todos os pares numa unica execucao.
- Simples de implementar e explicar.
- Pode detectar ciclos negativos pela diagonal da matriz.

Limitacoes:

- Menos eficiente em grafos grandes ou esparsos.
- Usa mais memoria que Dijkstra.

### 3.4 Comparacao entre Dijkstra e Floyd-Warshall

| Criterio | Dijkstra | Floyd-Warshall |
|---|---|---|
| Problema resolvido | Uma origem para todos os destinos | Todos os pares |
| Estrutura principal | Lista de adjacencia + heap | Matriz de distancias |
| Complexidade temporal | `O((V + E) log V)` | `O(V^3)` |
| Complexidade espacial | `O(V)` | `O(V^2)` |
| Melhor caso de uso | Consulta individual de rota | Tabela completa de distancias |
| Pesos negativos | Nao suporta | Suporta, se nao houver ciclo negativo |

## 4. Desenho do sistema

Descrever os modulos:

- `grafo.py`: define a classe `Grafo` e cria os datasets.
- `dijkstra.py`: calcula rotas a partir de uma origem.
- `floyd_warshall.py`: calcula a matriz de todas as rotas.
- `visualizacao.py`: gera a visualizacao grafica.
- `main.py`: interface de consola.
- `gerar_captura.py`: cria imagens para anexar ao relatorio.

Inserir um diagrama simples:

```text
Utilizador
   |
   v
main.py
   |
   +--> grafo.py
   +--> dijkstra.py
   +--> floyd_warshall.py
   +--> visualizacao.py
```

## 5. Implementacao

### 5.1 Estrutura do grafo

Explicar que `self.adjacencia` e um dicionario onde cada chave e um no e cada valor e uma lista de pares `(vizinho, peso)`.

### 5.2 Dijkstra

Explicar inicializacao, fila de prioridade, relaxamento e reconstrucao do caminho.

### 5.3 Floyd-Warshall

Explicar inicializacao da matriz, preenchimento com arestas, tres ciclos aninhados, matriz `proximo` e deteccao de ciclos negativos.

### 5.4 Visualizacao

Explicar que NetworkX e usado para representar graficamente o grafo e Matplotlib para desenhar/exportar a imagem. A rota optima e destacada com cor diferente.

### 5.5 Modo cosmico

Apresentar como extensao criativa, nao como requisito principal. Explicar que planetas, estrelas e buracos negros tambem podem ser modelados como nos de um grafo ponderado. Reforcar que o dataset principal avaliado e o das cidades de Angola.

## 6. Resultados e analise experimental

Preencher depois de executar a aplicacao.

Exemplo de tabela:

| Origem | Destino | Algoritmo | Caminho | Distancia | Tempo (ms) | Memoria aprox. (KB) |
|---|---|---|---|---:|---:|---:|
| Luanda | Menongue | Dijkstra | Luanda -> Malanje -> Huambo -> Menongue | 1379 km | [medir] | [medir] |
| Luanda | Menongue | Floyd-Warshall | Luanda -> Malanje -> Huambo -> Menongue | 1379 km | [medir] | [medir] |

Analisar:

- Se os dois algoritmos encontraram a mesma distancia.
- Qual foi mais rapido no teste.
- Qual usou mais memoria.
- Por que Floyd-Warshall calcula mais informacao que Dijkstra.

## 7. Conclusoes

Concluir que o sistema cumpre os requisitos funcionais do Tema 2: grafo com 10 nos e 15 arestas, implementacao de Dijkstra, implementacao de Floyd-Warshall, visualizacao grafica, interface de seleccao de origem/destino e comparacao entre algoritmos.

Mencionar limitacoes:

- As distancias sao aproximadas.
- A interface e de consola.
- O dataset e pequeno, adequado para demonstracao academica.

Propostas de melhoria:

- Interface web ou desktop.
- Dados reais de mapas.
- Exportacao automatica de relatorios.
- Animacao passo a passo dos algoritmos.

## 8. Referencias bibliograficas iniciais

> Converter para APA 7 na versao final.

- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press.
- Sedgewick, R., & Wayne, K. (2011). *Algorithms* (4th ed.). Addison-Wesley.
- Python Software Foundation. (2026). *heapq - Heap queue algorithm*. https://docs.python.org/3/library/heapq.html
- Python Software Foundation. (2026). *time - Time access and conversions*. https://docs.python.org/3/library/time.html
- NetworkX Developers. (2026). *Graph - Undirected graphs with self loops*. https://networkx.org/documentation/stable/reference/classes/graph.html
- NetworkX Developers. (2026). *Drawing*. https://networkx.org/documentation/stable/reference/drawing.html
- Matplotlib Developers. (2026). *matplotlib.pyplot.savefig*. https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html
- CP-Algorithms. (n.d.). *Dijkstra - finding shortest paths from given vertex*. https://cp-algorithms.com/graph/dijkstra.html

## 9. Anexos

Incluir:

- Codigo fonte completo.
- Captura `captura_rota_luanda_menongue.png`.
- Captura opcional `captura_rota_cosmica.png`.
- Tabela de testes.
- Declaracao de uso de IA, se exigido pelo docente.
