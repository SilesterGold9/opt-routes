# Simulador de Rotas Optimas usando Grafos

Projecto final de Estrutura de Dados e Algoritmos II, Tema 2.

O sistema modela uma rede de cidades de Angola como um grafo ponderado nao dirigido. Cada cidade e um no, cada estrada e uma aresta, e cada peso representa a distancia aproximada em quilometros.

## Requisitos atendidos

- Grafo com 10 nos e 15 arestas ponderadas.
- Algoritmo de Dijkstra com fila de prioridade (`heapq`) para consultar a rota mais curta entre origem e destino.
- Algoritmo de Floyd-Warshall para calcular a matriz de distancias minimas entre todos os pares.
- Visualizacao grafica com NetworkX e Matplotlib, destacando a rota optima encontrada.
- Interface de consola para escolher origem, destino e tipo de consulta.
- Comparacao experimental entre Dijkstra e Floyd-Warshall com tempo de execucao, memoria aproximada, complexidade e casos de uso.
- Deteccao de ciclos negativos no algoritmo de Floyd-Warshall.
- Modo visual extra com um grafo cosmico, demonstrando que os algoritmos funcionam para qualquer grafo ponderado.

## Como executar

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Executar a aplicacao:

```bash
python main.py
```

Ao iniciar, escolher:

- `1. Cidades de Angola`: modo recomendado para avaliacao.
- `2. Rotas Cosmicas`: modo extra com planetas, estrelas e buracos negros.

Gerar capturas das rotas para anexar ao relatorio:

```bash
python gerar_captura.py
```

Este comando cria:

- `captura_rota_luanda_menongue.png`: imagem recomendada para o relatorio do exame.
- `captura_rota_cosmica.png`: imagem extra do modo cosmico.

## Estrutura dos ficheiros

- `grafo.py`: estrutura do grafo, dados das cidades de Angola e dados opcionais das rotas cosmicas.
- `dijkstra.py`: implementacao do algoritmo de Dijkstra e reconstrucao do caminho.
- `floyd_warshall.py`: implementacao do Floyd-Warshall, reconstrucao do caminho e deteccao de ciclos negativos.
- `visualizacao.py`: desenho do grafo e destaque da rota optima.
- `main.py`: interface de consola e comparacao dos algoritmos.
- `gerar_captura.py`: gera uma imagem PNG com uma rota optima destacada.

## Observacao sobre outros temas de grafo

O mesmo codigo funciona com planetas, estrelas, buracos negros ou outros pontos, desde que sejam representados como nos, arestas e pesos. O projecto inclui um modo extra chamado "Rotas Cosmicas" com planetas, estrelas e buracos negros.

Para a entrega, o conjunto principal deve continuar a usar cidades de Angola, porque o enunciado do Tema 2 pede explicitamente um exemplo com campus universitario ou cidades de Angola. O modo cosmico deve ser apresentado apenas como extensao criativa.

## Sugestao para o relatorio

Na secao de resultados, incluir uma tabela com:

- Origem e destino testados.
- Caminho encontrado por Dijkstra.
- Caminho encontrado por Floyd-Warshall.
- Distancia total.
- Tempo de execucao de cada algoritmo.
- Memoria aproximada usada por cada estrutura de resultado.

Na conclusao, explicar que Dijkstra e mais adequado para consultas individuais, enquanto Floyd-Warshall e mais adequado quando se pretende consultar rapidamente distancias entre todos os pares de nos depois de uma fase inicial de pre-processamento.
