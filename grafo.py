class Grafo:
    def __init__(self):
        self.adjacencia = {}
    
    def adicionar_no(self, cidade):
        if cidade not in self.adjacencia:
            self.adjacencia[cidade] = []
    
    def adicionar_aresta(self, cidade1, cidade2, distancia):
        self.adjacencia[cidade1].append((cidade2, distancia))
        self.adjacencia[cidade2].append((cidade1, distancia))
    
    def nos(self):
        return list(self.adjacencia.keys())
    
    def vizinhos(self, cidade):
        return self.adjacencia[cidade]
    
def criar_grafo_angola():
    g = Grafo()

    cidades = [
        "Lubango","Benguela","Luanda","Huambo",
        "Namibe", "Malanje", "Uige", "Cabinda",
        "Saurimo", "Menongue"
    ]

    for cidade in cidades:
        g.adicionar_no(cidade)
    
    estradas = [
        ("Luanda", "Malanje", 379),
        ("Luanda", "Uige", 354),
        ("Luanda", "Cabinda", 594),
        ("Luanda", "Benguela", 600),
        ("Uige", "Cabinda", 450),
        ("Uige", "Malanje", 320),
        ("Malanje", "Saurimo", 740),
        ("Benguela", "Huambo", 250),
        ("Benguela", "Namibe", 300),
        ("Huambo", "Lubango", 250),
        ("Huambo", "Menongue", 540),
        ("Huambo", "Malanje", 460),
        ("Lubango", "Namibe", 210),
        ("Lubango", "Menongue", 490),
        ("Saurimo", "Menongue", 680)
    ]
    for c1, c2, dist in estradas:
        g.adicionar_aresta(c1, c2, dist)

    return g


def criar_grafo_cosmico():
    g = Grafo()

    corpos = [
        "Earth", "Mars", "Jupiter", "Saturn",
        "Neptune", "Proxima b", "Betelgeuse", "Sirius",
        "Cygnus X-1", "Sagittarius A*"
    ]

    for corpo in corpos:
        g.adicionar_no(corpo)

    rotas = [
        ("Earth", "Mars", 78),
        ("Earth", "Jupiter", 628),
        ("Mars", "Jupiter", 550),
        ("Jupiter", "Saturn", 651),
        ("Saturn", "Neptune", 1430),
        ("Neptune", "Proxima b", 4240),
        ("Proxima b", "Sirius", 860),
        ("Sirius", "Betelgeuse", 642),
        ("Betelgeuse", "Cygnus X-1", 6070),
        ("Cygnus X-1", "Sagittarius A*", 26000),
        ("Jupiter", "Sirius", 1150),
        ("Saturn", "Betelgeuse", 1300),
        ("Mars", "Proxima b", 4400),
        ("Neptune", "Cygnus X-1", 7200),
        ("Earth", "Sirius", 1870),
    ]

    for origem, destino, custo in rotas:
        g.adicionar_aresta(origem, destino, custo)

    return g

if __name__== "__main__":
    g = criar_grafo_angola()
    print("Cidades:", g.nos())
    print("\nVizinhos de Luanda:")
    for vizinho, dist in g.vizinhos("Luanda"):
        print(f" -> {vizinho}: {dist} Km")
