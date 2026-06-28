import random

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx


POSICOES_ANGOLA = {
    "Luanda": (13.23, -8.84),
    "Malanje": (16.34, -9.54),
    "Uige": (15.06, -7.61),
    "Cabinda": (12.19, -5.55),
    "Benguela": (13.40, -12.58),
    "Huambo": (15.74, -12.78),
    "Namibe": (12.15, -15.19),
    "Lubango": (13.49, -14.92),
    "Saurimo": (20.39, -9.66),
    "Menongue": (17.69, -14.66),
}

POSICOES_COSMICAS = {
    "Earth": (0.0, 0.0),
    "Mars": (1.2, 0.35),
    "Jupiter": (2.4, -0.15),
    "Saturn": (3.6, 0.55),
    "Neptune": (4.8, -0.35),
    "Proxima b": (6.0, 0.25),
    "Sirius": (7.2, -0.25),
    "Betelgeuse": (8.4, 0.65),
    "Cygnus X-1": (9.6, -0.1),
    "Sagittarius A*": (10.8, 0.35),
}

TEMAS = {
    "angola": {
        "fundo": "#f8fafc",
        "painel": "#ffffff",
        "texto": "#0f172a",
        "texto_suave": "#475569",
        "aresta": "#94a3b8",
        "aresta_rota": "#f59e0b",
        "origem": "#16a34a",
        "destino": "#dc2626",
        "intermedio": "#f97316",
        "normal": "#2563eb",
        "peso": "#334155",
        "titulo": "Simulador de Rotas Optimas - Angola",
    },
    "cosmico": {
        "fundo": "#060712",
        "painel": "#101426",
        "texto": "#f8fafc",
        "texto_suave": "#aab6d3",
        "aresta": "#364264",
        "aresta_rota": "#22d3ee",
        "origem": "#34d399",
        "destino": "#fb7185",
        "intermedio": "#facc15",
        "normal": "#8b5cf6",
        "peso": "#cbd5e1",
        "titulo": "Simulador de Rotas Cosmicas",
    },
}


def desenhar_grafo(
    grafo,
    caminho=None,
    titulo=None,
    salvar_em=None,
    mostrar=True,
    tema="angola",
    unidade="km",
):
    estilo = TEMAS.get(tema, TEMAS["angola"])
    pos = escolher_posicoes(grafo, tema)
    rede = criar_rede_networkx(grafo)
    caminho = caminho or []
    distancia_total = calcular_distancia_rota(grafo, caminho)
    arestas_rota = obter_arestas_rota(caminho)

    fig, ax = plt.subplots(figsize=(15, 9), constrained_layout=True)
    fig.patch.set_facecolor(estilo["fundo"])
    ax.set_facecolor(estilo["fundo"])

    if tema == "cosmico":
        desenhar_estrelas(ax, pos)

    desenhar_arestas(ax, rede, pos, arestas_rota, estilo, tema)
    desenhar_nos(ax, rede, pos, caminho, estilo, tema)
    desenhar_labels(ax, rede, pos, estilo, tema)
    desenhar_pesos(ax, rede, pos, estilo, unidade, tema)
    desenhar_painel(ax, caminho, distancia_total, estilo, unidade)
    desenhar_legenda(ax, estilo)

    ax.set_title(
        titulo or estilo["titulo"],
        color=estilo["texto"],
        fontsize=19,
        fontweight="bold",
        loc="left",
        pad=18,
    )
    ax.axis("off")
    ajustar_limites(ax, pos)

    if salvar_em:
        plt.savefig(
            salvar_em,
            dpi=170,
            bbox_inches="tight",
            facecolor=fig.get_facecolor(),
        )
    if mostrar:
        plt.show()
    else:
        plt.close(fig)


def criar_rede_networkx(grafo):
    rede = nx.Graph()
    for no in grafo.nos():
        rede.add_node(no)
    for no in grafo.nos():
        for vizinho, peso in grafo.vizinhos(no):
            if not rede.has_edge(no, vizinho):
                rede.add_edge(no, vizinho, weight=peso)
    return rede


def escolher_posicoes(grafo, tema):
    posicoes = POSICOES_COSMICAS if tema == "cosmico" else POSICOES_ANGOLA
    faltando = [no for no in grafo.nos() if no not in posicoes]
    if faltando:
        rede = criar_rede_networkx(grafo)
        return nx.spring_layout(rede, seed=8)
    return {no: posicoes[no] for no in grafo.nos()}


def obter_arestas_rota(caminho):
    arestas = set()
    for i in range(len(caminho) - 1):
        arestas.add((caminho[i], caminho[i + 1]))
        arestas.add((caminho[i + 1], caminho[i]))
    return arestas


def calcular_distancia_rota(grafo, caminho):
    total = 0
    for origem, destino in zip(caminho, caminho[1:]):
        for vizinho, peso in grafo.vizinhos(origem):
            if vizinho == destino:
                total += peso
                break
    return total


def desenhar_estrelas(ax, pos):
    random.seed(13)
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    min_x, max_x = min(xs) - 0.7, max(xs) + 0.7
    min_y, max_y = min(ys) - 0.7, max(ys) + 0.7

    estrelas_x = [random.uniform(min_x, max_x) for _ in range(170)]
    estrelas_y = [random.uniform(min_y, max_y) for _ in range(170)]
    tamanhos = [random.uniform(2, 12) for _ in range(170)]
    ax.scatter(estrelas_x, estrelas_y, s=tamanhos, c="#e0f2fe", alpha=0.22, zorder=0)


def desenhar_arestas(ax, rede, pos, arestas_rota, estilo, tema):
    normais = [(u, v) for u, v in rede.edges() if (u, v) not in arestas_rota]
    destaque = [(u, v) for u, v in rede.edges() if (u, v) in arestas_rota]
    curva = "arc3,rad=0.10" if tema == "cosmico" else "arc3,rad=0.03"

    nx.draw_networkx_edges(
        rede,
        pos,
        ax=ax,
        edgelist=normais,
        edge_color=estilo["aresta"],
        width=1.8,
        alpha=0.55,
        connectionstyle=curva,
    )

    if destaque:
        nx.draw_networkx_edges(
            rede,
            pos,
            ax=ax,
            edgelist=destaque,
            edge_color=estilo["aresta_rota"],
            width=8.5,
            alpha=0.16,
            connectionstyle=curva,
        )
        nx.draw_networkx_edges(
            rede,
            pos,
            ax=ax,
            edgelist=destaque,
            edge_color=estilo["aresta_rota"],
            width=3.8,
            alpha=0.95,
            arrows=True,
            arrowstyle="-|>",
            arrowsize=16,
            connectionstyle=curva,
        )


def desenhar_nos(ax, rede, pos, caminho, estilo, tema):
    nos_rota = set(caminho)
    cores = []
    tamanhos = []

    for no in rede.nodes():
        if caminho and no == caminho[0]:
            cores.append(estilo["origem"])
            tamanhos.append(1120)
        elif caminho and no == caminho[-1]:
            cores.append(estilo["destino"])
            tamanhos.append(1120)
        elif no in nos_rota:
            cores.append(estilo["intermedio"])
            tamanhos.append(920)
        else:
            cores.append(estilo["normal"])
            tamanhos.append(720 if tema == "cosmico" else 680)

    if tema == "cosmico":
        nx.draw_networkx_nodes(
            rede,
            pos,
            ax=ax,
            node_color=cores,
            node_size=[t * 1.9 for t in tamanhos],
            alpha=0.16,
            linewidths=0,
        )

    nx.draw_networkx_nodes(
        rede,
        pos,
        ax=ax,
        node_color=cores,
        node_size=tamanhos,
        alpha=0.98,
        edgecolors="#ffffff" if tema == "cosmico" else "#0f172a",
        linewidths=1.5,
    )


def desenhar_labels(ax, rede, pos, estilo, tema):
    labels = nx.draw_networkx_labels(
        rede,
        pos,
        ax=ax,
        font_color=estilo["texto"],
        font_size=9 if tema == "cosmico" else 8,
        font_weight="bold",
    )
    for texto in labels.values():
        texto.set_path_effects([pe.withStroke(linewidth=3.5, foreground=estilo["fundo"])])


def desenhar_pesos(ax, rede, pos, estilo, unidade, tema):
    pesos = {
        (u, v): f"{dado['weight']} {unidade}"
        for u, v, dado in rede.edges(data=True)
    }
    labels = nx.draw_networkx_edge_labels(
        rede,
        pos,
        ax=ax,
        edge_labels=pesos,
        font_color=estilo["peso"],
        font_size=7,
        rotate=False,
        bbox=dict(
            boxstyle="round,pad=0.22",
            facecolor=estilo["painel"],
            edgecolor="none",
            alpha=0.88 if tema == "cosmico" else 0.82,
        ),
    )
    for texto in labels.values():
        texto.set_path_effects([pe.withStroke(linewidth=1.8, foreground=estilo["painel"])])


def desenhar_painel(ax, caminho, distancia_total, estilo, unidade):
    if not caminho:
        return

    paragens = max(len(caminho) - 2, 0)
    resumo = (
        f"Origem: {caminho[0]}\n"
        f"Destino: {caminho[-1]}\n"
        f"Custo total: {distancia_total} {unidade}\n"
        f"Paragens intermedias: {paragens}\n"
        f"Rota: {' -> '.join(caminho)}"
    )
    ax.text(
        0.015,
        0.02,
        resumo,
        transform=ax.transAxes,
        ha="left",
        va="bottom",
        color=estilo["texto"],
        fontsize=9.5,
        linespacing=1.45,
        bbox=dict(
            boxstyle="round,pad=0.7,rounding_size=0.08",
            facecolor=estilo["painel"],
            edgecolor=estilo["aresta_rota"],
            linewidth=1.2,
            alpha=0.94,
        ),
    )


def desenhar_legenda(ax, estilo):
    legenda = [
        mpatches.Patch(color=estilo["origem"], label="Origem"),
        mpatches.Patch(color=estilo["destino"], label="Destino"),
        mpatches.Patch(color=estilo["intermedio"], label="Intermedio"),
        mpatches.Patch(color=estilo["normal"], label="Outros nos"),
        mpatches.Patch(color=estilo["aresta_rota"], label="Rota optima"),
    ]
    ax.legend(
        handles=legenda,
        loc="upper right",
        facecolor=estilo["painel"],
        edgecolor=estilo["aresta"],
        labelcolor=estilo["texto"],
        fontsize=9,
        framealpha=0.92,
    )


def ajustar_limites(ax, pos):
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    margem_x = max((max(xs) - min(xs)) * 0.11, 0.8)
    margem_y = max((max(ys) - min(ys)) * 0.18, 0.8)
    ax.set_xlim(min(xs) - margem_x, max(xs) + margem_x)
    ax.set_ylim(min(ys) - margem_y, max(ys) + margem_y)
