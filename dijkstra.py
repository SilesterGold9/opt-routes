# dijkstra.py
import heapq  # fila de prioridade (min-heap)

def dijkstra(grafo, origem):
    """
    Calcula o caminho mais curto da origem para todos os outros nós.
    Retorna:
        distancias — dicionário com a menor distância até cada cidade
        anteriores — dicionário para reconstruir o caminho percorrido
    """

    # Passo 1: inicializar todas as distâncias como infinito
    distancias = {no: float('inf') for no in grafo.nos()}
    distancias[origem] = 0

    # anteriores[cidade] = de onde viemos para chegar a esta cidade
    anteriores = {no: None for no in grafo.nos()}

    # Fila de prioridade: (distancia_atual, cidade)
    # heapq sempre coloca o menor elemento na frente
    fila = [(0, origem)]

    visitados = set()

    while fila:
        # Passo 2: pegar a cidade com menor distância conhecida
        distancia_atual, cidade_atual = heapq.heappop(fila)

        # Se já visitamos esta cidade, ignorar
        if cidade_atual in visitados:
            continue
        visitados.add(cidade_atual)

        # Passo 3: verificar todos os vizinhos
        for vizinho, peso in grafo.vizinhos(cidade_atual):
            if vizinho in visitados:
                continue

            # Distância candidata: caminho atual + estrada até ao vizinho
            distancia_candidata = distancia_atual + peso

            # Passo 4: relaxamento — atualizar se encontramos caminho mais curto
            if distancia_candidata < distancias[vizinho]:
                distancias[vizinho] = distancia_candidata
                anteriores[vizinho] = cidade_atual
                heapq.heappush(fila, (distancia_candidata, vizinho))

    return distancias, anteriores


def reconstruir_caminho(anteriores, origem, destino):
    """
    Usa o dicionário 'anteriores' para reconstruir
    o caminho completo de origem até destino.
    """
    caminho = []
    cidade_atual = destino

    # Começa no destino e vai andando para trás
    while cidade_atual is not None:
        caminho.append(cidade_atual)
        cidade_atual = anteriores[cidade_atual]

    caminho.reverse()  # inverter para ficar origem → destino

    # Se o caminho não começa na origem, não existe rota
    if caminho[0] != origem:
        return []

    return caminho


# Teste rápido
if __name__ == "__main__":
    from grafo import criar_grafo_angola

    g = criar_grafo_angola()

    origem  = "Luanda"
    destino = "Menongue"

    distancias, anteriores = dijkstra(g, origem)
    caminho = reconstruir_caminho(anteriores, origem, destino)

    print(f"Origem:  {origem}")
    print(f"Destino: {destino}")
    print(f"Caminho: {' → '.join(caminho)}")
    print(f"Distância total: {distancias[destino]} km")
    from visualizacao import desenhar_grafo

    desenhar_grafo(
        g,
        caminho=caminho,
        titulo=f"Rota óptima: {origem} → {destino} ({distancias[destino]} km)"
    )