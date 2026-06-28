# main.py
import time
import sys
from grafo import criar_grafo_angola, criar_grafo_cosmico
from dijkstra import dijkstra, reconstruir_caminho
from floyd_warshall import floyd_warshall, reconstruir_caminho_fw

try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass

# ── utilidades de apresentação ──────────────────────────────────────────────

def limpar():
    print("\n" * 2)

def separador(char="-", largura=55):
    print(char * largura)

def cabecalho(nome_mapa="Angola"):
    separador("=")
    print(f"  SIMULADOR DE ROTAS ÓPTIMAS — {nome_mapa.upper()}")
    print("  Dijkstra & Floyd-Warshall")
    separador("=")

def escolher_mapa():
    while True:
        limpar()
        separador("=")
        print("  ESCOLHE O MAPA")
        separador("=")
        print("  1. Cidades de Angola")
        print("  2. Rotas Cósmicas")
        separador()

        opcao = input("  Opção: ").strip()
        if opcao == "1":
            return {
                "grafo": criar_grafo_angola(),
                "nome": "Angola",
                "tema": "angola",
                "unidade": "km",
            }
        if opcao == "2":
            return {
                "grafo": criar_grafo_cosmico(),
                "nome": "Rotas Cósmicas",
                "tema": "cosmico",
                "unidade": "UC",
            }
        print("  ✗ Opção inválida.")
        input("\n  Prima Enter para tentar novamente...")

def memoria_aproximada(objeto, visitados=None):
    if visitados is None:
        visitados = set()

    identificador = id(objeto)
    if identificador in visitados:
        return 0
    visitados.add(identificador)

    tamanho = sys.getsizeof(objeto)
    if isinstance(objeto, dict):
        tamanho += sum(
            memoria_aproximada(chave, visitados) + memoria_aproximada(valor, visitados)
            for chave, valor in objeto.items()
        )
    elif isinstance(objeto, (list, tuple, set)):
        tamanho += sum(memoria_aproximada(item, visitados) for item in objeto)

    return tamanho

def listar_nomes_cidades(cidades, titulo="Cidades disponíveis"):
    print(f"\n{titulo}:\n")
    for i, cidade in enumerate(cidades, 1):
        print(f"  {i:2}. {cidade}")
    print()

def visualizar_rota(grafo, caminho, titulo, tema="angola", unidade="km"):
    try:
        from visualizacao import desenhar_grafo
    except ModuleNotFoundError as erro:
        print(f"\n  Não foi possível abrir a visualização: falta instalar {erro.name}.")
        print("  Executa: pip install -r requirements.txt")
        return

    desenhar_grafo(
        grafo,
        caminho=caminho,
        titulo=titulo,
        tema=tema,
        unidade=unidade,
    )

def listar_cidades(grafo):
    cidades = sorted(grafo.nos())
    listar_nomes_cidades(cidades)
    return cidades

def escolher_cidade(cidades, papel):
    while True:
        try:
            escolha = int(input(f"  Escolhe a {papel} (número): "))
            if 1 <= escolha <= len(cidades):
                return cidades[escolha - 1]
            print(f"  ✗ Número inválido. Escolhe entre 1 e {len(cidades)}.")
        except ValueError:
            print("  ✗ Introduz um número.")

# ── menus de funcionalidade ──────────────────────────────────────────────────

def menu_dijkstra(grafo, contexto):
    separador()
    print("  DIJKSTRA — Rota mais curta entre dois pontos")
    separador()

    cidades = listar_cidades(grafo)
    origem  = escolher_cidade(cidades, "origem")

    cidades_destino = [c for c in cidades if c != origem]
    print(f"\n  Origem seleccionada: {origem}")
    print("\nCidades disponíveis para destino:\n")
    for i, cidade in enumerate(cidades_destino, 1):
        print(f"  {i:2}. {cidade}")
    print()

    destino = escolher_cidade(cidades_destino, "destino")

    print(f"\n  A calcular rota {origem} → {destino}...")

    inicio = time.perf_counter()
    distancias, anteriores = dijkstra(grafo, origem)
    fim = time.perf_counter()
    tempo_ms = (fim - inicio) * 1000

    caminho = reconstruir_caminho(anteriores, origem, destino)

    separador()
    if not caminho:
        print(f"  ✗ Não existe rota entre {origem} e {destino}.")
        return

    print(f"  Caminho:        {' → '.join(caminho)}")
    print(f"  Distância:      {distancias[destino]} {contexto['unidade']}")
    print(f"  Nº de paragens: {len(caminho) - 2} cidade(s) intermédia(s)")
    print(f"  Tempo cálculo:  {tempo_ms:.4f} ms")
    separador()

    ver = input("\n  Visualizar no mapa? (s/n): ").strip().lower()
    if ver == "s":
        visualizar_rota(
            grafo,
            caminho=caminho,
            titulo=f"Dijkstra: {origem} → {destino} | {distancias[destino]} {contexto['unidade']}",
            tema=contexto["tema"],
            unidade=contexto["unidade"],
        )


def menu_floyd_warshall(grafo, contexto):
    separador()
    print("  FLOYD-WARSHALL — Matriz de distâncias mínimas")
    separador()

    print("\n  A calcular todas as rotas...")

    inicio = time.perf_counter()
    dist, proximo, nos = floyd_warshall(grafo)
    fim = time.perf_counter()
    tempo_ms = (fim - inicio) * 1000

    print(f"  Tempo cálculo: {tempo_ms:.4f} ms")
    print(f"  Pares calculados: {len(nos) * (len(nos) - 1)} rotas\n")

    # Imprimir matriz
    separador()
    print(f"  MATRIZ DE DISTÂNCIAS MÍNIMAS ({contexto['unidade']})\n")
    col = 11
    print(" " * col + "".join(f"{n[:col]:>{col}}" for n in nos))
    separador()

    indice = {cidade: i for i, cidade in enumerate(nos)}
    for origem_linha in nos:
        i = indice[origem_linha]
        linha = f"{origem_linha[:col]:>{col}}"
        for j in range(len(nos)):
            val = dist[i][j]
            linha += f"{val:>{col}.0f}" if val != float('inf') else f"{'∞':>{col}}"
        print(linha)

    separador()

    # Consulta de rota específica
    print("\n  Queres consultar um caminho específico? (s/n): ", end="")
    if input().strip().lower() != "s":
        return

    cidades = sorted(grafo.nos())
    listar_cidades(grafo)
    origem  = escolher_cidade(cidades, "origem")
    cidades_destino = [c for c in cidades if c != origem]
    listar_nomes_cidades(cidades_destino, "Cidades disponíveis para destino")
    destino = escolher_cidade(cidades_destino, "destino")

    i = indice[origem]
    j = indice[destino]
    caminho = reconstruir_caminho_fw(proximo, nos, origem, destino)

    separador()
    print(f"  Caminho:   {' → '.join(caminho)}")
    print(f"  Distância: {dist[i][j]} {contexto['unidade']}")
    separador()

    ver = input("\n  Visualizar no mapa? (s/n): ").strip().lower()
    if ver == "s":
        visualizar_rota(
            grafo,
            caminho=caminho,
            titulo=f"Floyd-Warshall: {origem} → {destino} | {dist[i][j]} {contexto['unidade']}",
            tema=contexto["tema"],
            unidade=contexto["unidade"],
        )


def menu_comparacao(grafo, contexto):
    separador()
    print("  COMPARAÇÃO — Dijkstra vs Floyd-Warshall")
    separador()

    cidades = listar_cidades(grafo)
    origem  = escolher_cidade(cidades, "origem")
    cidades_destino = [c for c in cidades if c != origem]
    listar_nomes_cidades(cidades_destino, "Cidades disponíveis para destino")
    destino = escolher_cidade(cidades_destino, "destino")

    print(f"\n  A comparar algoritmos para {origem} → {destino}...\n")

    # Dijkstra
    inicio = time.perf_counter()
    distancias, anteriores = dijkstra(grafo, origem)
    fim = time.perf_counter()
    tempo_dijk = (fim - inicio) * 1000
    caminho_dijk = reconstruir_caminho(anteriores, origem, destino)
    memoria_dijk = memoria_aproximada(distancias) + memoria_aproximada(anteriores)

    # Floyd-Warshall
    inicio = time.perf_counter()
    dist_fw, proximo, nos = floyd_warshall(grafo)
    fim = time.perf_counter()
    tempo_fw = (fim - inicio) * 1000
    caminho_fw = reconstruir_caminho_fw(proximo, nos, origem, destino)
    indice = {cidade: i for i, cidade in enumerate(nos)}
    dist_total_fw = dist_fw[indice[origem]][indice[destino]]
    memoria_fw = memoria_aproximada(dist_fw) + memoria_aproximada(proximo)

    separador()
    print(f"  {'':25} {'Dijkstra':>12} {'Floyd-Warshall':>16}")
    separador("-")
    rotulo_distancia = f"Distância ({contexto['unidade']})"
    print(f"  {rotulo_distancia:25} {distancias[destino]:>12} {dist_total_fw:>16.0f}")
    print(f"  {'Tempo de cálculo (ms)':25} {tempo_dijk:>12.4f} {tempo_fw:>16.4f}")
    print(f"  {'Memória aprox. (KB)':25} {memoria_dijk / 1024:>12.2f} {memoria_fw / 1024:>16.2f}")
    print(f"  {'Complexidade':25} {'O((V+E)logV)':>12} {'O(V³)':>16}")
    print(f"  {'Pares calculados':25} {'1':>12} {len(nos)**2:>16}")
    separador()

    print(f"\n  Caminho Dijkstra:        {' → '.join(caminho_dijk)}")
    print(f"  Caminho Floyd-Warshall:  {' → '.join(caminho_fw)}")
    print("\n  Uso recomendado:")
    print("  - Dijkstra: melhor para consultar uma rota a partir de uma origem.")
    print("  - Floyd-Warshall: melhor quando precisamos de todas as rotas entre todos os pares.")
    separador()

    ver = input("\n  Visualizar rota no mapa? (s/n): ").strip().lower()
    if ver == "s":
        visualizar_rota(
            grafo,
            caminho=caminho_dijk,
            titulo=f"Comparação: {origem} → {destino} | {distancias[destino]} {contexto['unidade']}",
            tema=contexto["tema"],
            unidade=contexto["unidade"],
        )


# ── loop principal ───────────────────────────────────────────────────────────

def main():
    contexto = escolher_mapa()
    grafo = contexto["grafo"]

    while True:
        limpar()
        cabecalho(contexto["nome"])
        print(f"  Mapa activo: {contexto['nome']}")
        print("  1. Rota mais curta (Dijkstra)")
        print("  2. Matriz de todas as rotas (Floyd-Warshall)")
        print("  3. Comparação Dijkstra vs Floyd-Warshall")
        print("  4. Trocar mapa")
        print("  0. Sair")
        separador()

        opcao = input("  Opção: ").strip()

        if opcao == "1":
            menu_dijkstra(grafo, contexto)
        elif opcao == "2":
            menu_floyd_warshall(grafo, contexto)
        elif opcao == "3":
            menu_comparacao(grafo, contexto)
        elif opcao == "4":
            contexto = escolher_mapa()
            grafo = contexto["grafo"]
            continue
        elif opcao == "0":
            print("\n  Até logo.\n")
            break
        else:
            print("  ✗ Opção inválida.")

        input("\n  Prima Enter para continuar...")


if __name__ == "__main__":
    main()
