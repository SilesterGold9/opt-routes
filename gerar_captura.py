from dijkstra import dijkstra, reconstruir_caminho
from grafo import criar_grafo_angola, criar_grafo_cosmico
from visualizacao import desenhar_grafo


def gerar(grafo, origem, destino, arquivo, tema, unidade):
    distancias, anteriores = dijkstra(grafo, origem)
    caminho = reconstruir_caminho(anteriores, origem, destino)

    desenhar_grafo(
        grafo,
        caminho=caminho,
        titulo=f"Rota optima: {origem} -> {destino} | {distancias[destino]} {unidade}",
        salvar_em=arquivo,
        mostrar=False,
        tema=tema,
        unidade=unidade,
    )

    print(f"Captura criada: {arquivo}")


def main():
    gerar(
        criar_grafo_angola(),
        "Luanda",
        "Menongue",
        "captura_rota_luanda_menongue.png",
        "angola",
        "km",
    )
    gerar(
        criar_grafo_cosmico(),
        "Earth",
        "Sagittarius A*",
        "captura_rota_cosmica.png",
        "cosmico",
        "UC",
    )


if __name__ == "__main__":
    main()
