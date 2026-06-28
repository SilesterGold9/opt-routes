# floyd_warshall.py

def floyd_warshall(grafo):
    """
    Calcula as distâncias mínimas entre todos os pares de nós.
    Retorna:
        dist      — matriz de distâncias mínimas
        proximo   — matriz para reconstruir caminhos
        nos       — lista ordenada de nós (para indexar a matriz)
    """

    nos = grafo.nos()
    n = len(nos)

    # Mapeamento cidade → índice numérico
    indice = {cidade: i for i, cidade in enumerate(nos)}

    # Passo 1: inicializar a matriz com infinito
    dist = [[float('inf')] * n for _ in range(n)]

    # Matriz para reconstrução de caminhos
    proximo = [[None] * n for _ in range(n)]

    # Passo 2: distância de cada nó para si mesmo é 0
    for i in range(n):
        dist[i][i] = 0

    # Passo 3: preencher com as arestas conhecidas
    for cidade in nos:
        i = indice[cidade]
        for vizinho, peso in grafo.vizinhos(cidade):
            j = indice[vizinho]
            dist[i][j] = peso
            proximo[i][j] = vizinho

    # Passo 4: o loop principal — tentar todos os nós como intermediários
    for k in range(n):
        for i in range(n):
            for j in range(n):
                # Passar por k é mais curto?
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    proximo[i][j] = proximo[i][k]

    ciclos_negativos = detectar_ciclos_negativos(dist, nos)
    if ciclos_negativos:
        raise ValueError(
            "O grafo contem ciclo(s) negativo(s): "
            + ", ".join(ciclos_negativos)
        )

    return dist, proximo, nos


def detectar_ciclos_negativos(dist, nos):
    """
    Em Floyd-Warshall, existe ciclo negativo quando a distancia
    minima de um no para ele proprio fica menor que zero.
    """
    return [no for i, no in enumerate(nos) if dist[i][i] < 0]


def reconstruir_caminho_fw(proximo, nos, origem, destino):
    """
    Reconstrói o caminho entre origem e destino
    usando a matriz 'proximo' do Floyd-Warshall.
    """
    indice = {cidade: i for i, cidade in enumerate(nos)}
    i = indice[origem]
    j = indice[destino]

    if proximo[i][j] is None:
        return []  # não existe caminho

    caminho = [origem]
    atual = origem

    while atual != destino:
        i_atual = indice[atual]
        atual = proximo[i_atual][j]
        caminho.append(atual)

    return caminho


# Teste rápido
if __name__ == "__main__":
    from grafo import criar_grafo_angola

    g = criar_grafo_angola()
    dist, proximo, nos = floyd_warshall(g)

    indice = {cidade: i for i, cidade in enumerate(nos)}

    # Testar o mesmo par que o Dijkstra
    origem  = "Luanda"
    destino = "Menongue"

    i = indice[origem]
    j = indice[destino]

    caminho = reconstruir_caminho_fw(proximo, nos, origem, destino)

    print(f"Origem:  {origem}")
    print(f"Destino: {destino}")
    print(f"Caminho: {' → '.join(caminho)}")
    print(f"Distância total: {dist[i][j]} km")

    # Bónus: mostrar a matriz completa
    print("\n--- Matriz de distâncias mínimas ---")
    header = f"{'':12}" + "".join(f"{n:12}" for n in nos)
    print(header)
    for i, origem_linha in enumerate(nos):
        linha = f"{origem_linha:12}"
        for j in range(len(nos)):
            val = dist[i][j]
            linha += f"{val:12.0f}" if val != float('inf') else f"{'∞':12}"
        print(linha)
