from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "ThemeExa" / "Template.docx"
OUTPUT = ROOT / "Relatorio_TF_EDA2_Tema2_Silvestre_Dourado.docx"
CAPTURA = ROOT / "captura_rota_luanda_menongue.png"


def remove_paragraph(paragraph):
    element = paragraph._element
    element.getparent().remove(element)
    paragraph._p = paragraph._element = None


def clear_body_after_cover(doc):
    for p in list(doc.paragraphs[50:]):
        remove_paragraph(p)


def set_run(run, bold=False, italic=False, size=11, color="111827"):
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor.from_string(color)


def set_paragraph(paragraph, after=6, before=0, line=1.15, justify=False):
    paragraph.paragraph_format.space_after = Pt(after)
    paragraph.paragraph_format.space_before = Pt(before)
    paragraph.paragraph_format.line_spacing = line
    if justify:
        paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY


def add_paragraph(doc, text="", style=None, bold=False, italic=False, size=11, color="111827", justify=True):
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    set_run(r, bold=bold, italic=italic, size=size, color=color)
    set_paragraph(p, justify=justify)
    return p


def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    r = p.add_run(text)
    if level == 1:
        set_run(r, bold=True, size=16, color="1F4E79")
        set_paragraph(p, before=14, after=8, line=1.1)
    elif level == 2:
        set_run(r, bold=True, size=13, color="2E74B5")
        set_paragraph(p, before=10, after=6, line=1.1)
    else:
        set_run(r, bold=True, size=11.5, color="1F4E79")
        set_paragraph(p, before=8, after=4, line=1.1)
    return p


def add_bullet(doc, text):
    style = "Listas" if "Listas" in [s.name for s in doc.styles] else None
    p = doc.add_paragraph(style=style)
    if style is None:
        text = "- " + text
    r = p.add_run(text)
    set_run(r)
    set_paragraph(p, after=3, justify=False)
    return p


def add_number(doc, text):
    style = "List Paragraph" if "List Paragraph" in [s.name for s in doc.styles] else None
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    set_run(r)
    set_paragraph(p, after=3, justify=False)
    return p


def shade_cell(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_text(cell, text, bold=False, color="111827", size=9):
    cell.text = ""
    p = cell.paragraphs[0]
    r = p.add_run(text)
    set_run(r, bold=bold, size=size, color=color)
    set_paragraph(p, after=0, justify=False)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def add_table(doc, headers, rows, widths_cm=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.autofit = False
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        set_cell_text(hdr[i], h, bold=True, color="FFFFFF", size=9)
        shade_cell(hdr[i], "1F4E79")
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            set_cell_text(cells[i], str(value), size=9)
    if widths_cm:
        for row in table.rows:
            for i, width in enumerate(widths_cm):
                row.cells[i].width = Cm(width)
    doc.add_paragraph()
    return table


def add_code_block(doc, code):
    p = doc.add_paragraph()
    set_paragraph(p, before=4, after=8, line=1.0, justify=False)
    for line in code.strip("\n").splitlines():
        r = p.add_run(line + "\n")
        r.font.name = "Consolas"
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor.from_string("111827")
    return p


def add_caption(doc, text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    set_run(r, italic=True, size=9, color="4B5563")
    set_paragraph(p, after=8, justify=False)


def add_page_break(doc):
    doc.add_page_break()


def add_requirement_mapping(doc):
    add_heading(doc, "2.3 Mapeamento dos requisitos do enunciado", 2)
    add_paragraph(
        doc,
        "Para garantir que o trabalho responde directamente às orientações do Tema 2, foi feita uma correspondência entre os requisitos funcionais e os elementos implementados no sistema. Esta matriz também serve como checklist de validação do projecto.",
    )
    add_table(
        doc,
        ["Requisito do Tema 2", "Como foi atendido no projecto", "Evidência"],
        [
            ["Grafo com pelo menos 10 nós e 15 arestas.", "O dataset principal possui 10 cidades de Angola e 15 ligações ponderadas.", "grafo.py e Anexo A."],
            ["Pesos atribuídos às arestas.", "Cada ligação possui uma distância aproximada em quilómetros.", "Tabela de dados do grafo."],
            ["Dijkstra para rota mais curta entre um par de nós.", "A função dijkstra calcula distâncias a partir de uma origem e reconstrói o caminho.", "dijkstra.py e menu 1."],
            ["Floyd-Warshall para todos os pares.", "A função floyd_warshall gera a matriz de distâncias mínimas e permite reconstrução.", "floyd_warshall.py e menu 2."],
            ["Visualização gráfica do grafo com rota destacada.", "visualizacao.py desenha nós, arestas, pesos e realça a rota óptima.", "Figura 4 e gerar_captura.py."],
            ["Interface para seleccionar origem e destino.", "main.py apresenta menus numerados para origem e destino.", "Interface de consola."],
            ["Comparação entre algoritmos.", "O menu de comparação apresenta tempo, memória, complexidade e casos de uso.", "Secções 7 e 8."],
        ],
        [4.5, 7.0, 4.0],
    )


def add_problem_model_section(doc):
    add_heading(doc, "3.5 Modelação do problema de rotas", 2)
    for text in [
        "O problema de rotas óptimas pode ser descrito formalmente como a procura de um caminho de custo mínimo entre dois vértices de um grafo ponderado. Dado um grafo G = (V, E), onde V representa o conjunto de nós e E representa o conjunto de arestas, procura-se uma sequência de vértices que ligue a origem ao destino e minimize a soma dos pesos das arestas percorridas.",
        "No caso deste projecto, cada vértice representa uma cidade angolana e cada aresta representa uma ligação possível entre duas cidades. O peso associado a cada aresta é a distância aproximada em quilómetros. O caminho óptimo não é necessariamente o caminho com menos paragens; ele é o caminho cuja soma das distâncias é menor. Por essa razão, uma rota com mais cidades intermédias pode ser escolhida se o custo total for inferior ao de uma ligação aparentemente mais directa.",
        "Esta distinção é importante porque demonstra a utilidade de algoritmos de grafos. Uma análise visual simples pode sugerir uma rota, mas o algoritmo calcula matematicamente a melhor alternativa de acordo com os pesos definidos. Assim, o sistema não depende de intuição ou tentativa manual, mas de uma estrutura de dados e de um procedimento algorítmico determinístico.",
        "A modelação também exige uma decisão sobre direccionalidade. Como o exemplo simula estradas entre cidades, adoptou-se um grafo não dirigido, assumindo que a deslocação pode ocorrer nos dois sentidos. Caso se estivesse a modelar ruas de sentido único, rotas aéreas específicas ou dependências académicas, um grafo dirigido seria mais adequado.",
    ]:
        add_paragraph(doc, text)


def add_weight_interpretation_section(doc):
    add_heading(doc, "3.6 Pesos, custos e interpretação", 2)
    for text in [
        "O peso de uma aresta é uma abstracção. Embora neste relatório o peso seja tratado como distância, o mesmo algoritmo poderia funcionar com tempo de viagem, consumo de combustível, preço, risco ou uma combinação ponderada de vários factores. Esta flexibilidade é uma das razões pelas quais grafos ponderados são muito usados em sistemas reais.",
        "É importante notar que Dijkstra exige pesos não negativos. Esta restrição é natural para distâncias rodoviárias, pois não existe uma estrada com distância negativa. Floyd-Warshall, por sua vez, pode trabalhar com pesos negativos, desde que não exista ciclo negativo. Um ciclo negativo permitiria reduzir indefinidamente o custo de uma rota, tornando o problema mal definido.",
        "No projecto, todos os pesos são positivos. Mesmo assim, a detecção de ciclos negativos foi implementada no módulo Floyd-Warshall para demonstrar domínio teórico do algoritmo e tornar o código mais robusto caso futuramente seja aplicado a outros contextos.",
    ]:
        add_paragraph(doc, text)


def add_literature_foundation_section(doc):
    add_heading(doc, "3.7 Fundamentação bibliográfica dos algoritmos", 2)
    for text in [
        "A fundamentação teórica deste trabalho apoia-se em referências clássicas de algoritmos e estruturas de dados. Cormen, Leiserson, Rivest e Stein apresentam os algoritmos de caminho mínimo como parte essencial da teoria de grafos, destacando a importância da relaxação de arestas, da escolha de estruturas auxiliares adequadas e da análise assintótica. A abordagem adoptada no projecto segue essa linha: primeiro define-se a estrutura do grafo e depois aplicam-se algoritmos especializados para extrair informação útil.",
        "Sedgewick e Wayne também tratam grafos como uma das estruturas centrais da computação, mostrando que muitos problemas aparentemente diferentes podem ser reduzidos a operações sobre vértices e arestas. Essa visão justifica a inclusão do modo cósmico como extensão: embora o domínio mude, a estrutura matemática permanece a mesma. O importante para o algoritmo não é se o nó representa uma cidade, um planeta ou um servidor, mas sim como os nós estão conectados e quais são os custos das ligações.",
        "A documentação oficial do Python foi usada para justificar a escolha do módulo heapq. Este módulo implementa uma fila de prioridade baseada em heap mínimo, adequada para retirar repetidamente o elemento com menor prioridade. Em Dijkstra, essa prioridade é a distância acumulada. Sem uma fila de prioridade, a selecção do próximo nó poderia ser feita por procura linear, tornando a implementação menos eficiente.",
        "A documentação do NetworkX e do Matplotlib fundamenta a parte de visualização. O projecto não usa estas bibliotecas para resolver o problema algorítmico principal; elas são usadas apenas para construir a representação visual do grafo e exportar capturas. Esta separação é importante porque mantém o objectivo académico: os algoritmos são implementados pelo estudante, enquanto as bibliotecas externas apoiam a apresentação gráfica.",
    ]:
        add_paragraph(doc, text)


def add_complexity_deep_dive(doc):
    add_heading(doc, "3.8 Análise de complexidade temporal e espacial", 2)
    for text in [
        "A análise de complexidade permite estimar como o algoritmo se comporta quando o tamanho da entrada cresce. No caso de grafos, o tamanho da entrada normalmente é descrito por dois valores: V, o número de vértices, e E, o número de arestas. Um algoritmo eficiente para grafos pequenos pode tornar-se impraticável quando V e E aumentam muito, por isso a escolha da técnica deve considerar o cenário de uso.",
        "Em Dijkstra com heap, cada inserção ou remoção da fila de prioridade custa O(log V). Como as arestas são examinadas durante o relaxamento, a complexidade fica O((V + E) log V). Esta forma é especialmente adequada para grafos esparsos, nos quais E é relativamente próximo de V. O grafo de Angola usado neste trabalho é esparso: possui 10 nós e 15 arestas, muito abaixo do máximo de 45 arestas possíveis num grafo não dirigido completo com 10 nós.",
        "A memória de Dijkstra cresce principalmente com o número de vértices. O algoritmo guarda um dicionário de distâncias, um dicionário de predecessores, um conjunto de visitados e uma fila de prioridade. Embora a fila possa conter mais de uma entrada para o mesmo nó em algumas implementações, o consumo continua muito menor que o de uma matriz V por V em grafos grandes.",
        "Floyd-Warshall possui complexidade O(V³) porque considera todos os vértices como intermediários e, para cada intermediário, percorre todos os pares de origem e destino. Esta complexidade não depende directamente do número de arestas, o que significa que o algoritmo faz praticamente o mesmo número de iterações em grafos densos e esparsos com o mesmo número de vértices. Por isso, ele é simples e poderoso, mas pode ser caro para redes grandes.",
        "A complexidade espacial de Floyd-Warshall é O(V²), pois são armazenadas matrizes de distâncias e de reconstrução de caminhos. Para 10 nós, isso é perfeitamente aceitável; para milhares de nós, a matriz pode tornar-se muito grande. Assim, no contexto do projecto, Floyd-Warshall é adequado para demonstrar todos os pares, mas Dijkstra continua mais prático para consultas isoladas.",
    ]:
        add_paragraph(doc, text)
    add_table(
        doc,
        ["Elemento analisado", "Dijkstra", "Floyd-Warshall"],
        [
            ["Entrada considerada", "V vértices e E arestas.", "V vértices."],
            ["Estrutura dominante", "Heap e lista de adjacência.", "Matriz V x V."],
            ["Crescimento temporal", "Aumenta com vértices e arestas.", "Aumenta cubicamentente com vértices."],
            ["Crescimento espacial", "Principalmente linear em V.", "Quadrático em V."],
            ["Impacto em grafos grandes", "Mais escalável para consultas pontuais.", "Pode tornar-se pesado, mas responde todos os pares."],
        ],
        [4.0, 5.8, 5.8],
    )


def add_tools_and_reproducibility_section(doc):
    add_heading(doc, "4.2 Ferramentas utilizadas e reprodutibilidade", 2)
    for text in [
        "A linguagem escolhida foi Python, por ser adequada para ensino de algoritmos, possuir sintaxe legível e permitir rápida prototipagem. A clareza do código é relevante num trabalho académico, pois facilita a defesa oral e a explicação de cada linha implementada.",
        "O módulo heapq foi usado em Dijkstra para implementar a fila de prioridade. A biblioteca NetworkX foi usada apenas para criar uma estrutura visual do grafo, e Matplotlib foi usada para desenhar e exportar as figuras. Esta divisão evita que bibliotecas externas resolvam o núcleo do problema, preservando a implementação manual dos algoritmos.",
        "Para melhorar a reprodutibilidade, foi criado o ficheiro requirements.txt com as dependências necessárias. Dessa forma, outro utilizador pode instalar as bibliotecas e executar o projecto num ambiente limpo. O ficheiro README.md descreve como executar a aplicação e como gerar capturas para o relatório.",
        "A reprodutibilidade é um critério importante porque um projecto funcional não deve depender apenas do computador onde foi desenvolvido. O professor ou outro colega deve conseguir instalar as dependências, executar main.py, escolher origem e destino e verificar os resultados apresentados no relatório.",
    ]:
        add_paragraph(doc, text)


def add_user_flow_section(doc):
    add_heading(doc, "4.3 Fluxo de utilização da aplicação", 2)
    for text in [
        "O fluxo de utilização começa com a escolha do mapa. A opção principal é Cidades de Angola, recomendada para a avaliação. A segunda opção é Rotas Cósmicas, mantida como demonstração extra. Depois da escolha, o utilizador acede ao menu principal, onde pode seleccionar Dijkstra, Floyd-Warshall, comparação ou troca de mapa.",
        "Na opção Dijkstra, o utilizador escolhe a cidade de origem e depois a cidade de destino. O sistema calcula a rota, mostra o caminho, a distância total, o número de paragens intermédias e o tempo de cálculo. Em seguida, pergunta se o utilizador deseja visualizar o mapa.",
        "Na opção Floyd-Warshall, o sistema calcula todas as rotas e imprime a matriz de distâncias mínimas. Depois, o utilizador pode consultar um caminho específico dentro da matriz. Esta funcionalidade mostra a diferença prática entre os algoritmos: Floyd-Warshall prepara uma visão global, enquanto Dijkstra responde directamente a uma consulta.",
        "Na opção de comparação, ambos os algoritmos são executados para o mesmo par de nós. O sistema apresenta distância, tempo, memória aproximada, complexidade e número de pares calculados. Esta opção foi desenhada para apoiar directamente a secção experimental do relatório.",
    ]:
        add_paragraph(doc, text)


def add_data_design_section(doc):
    add_heading(doc, "4.4 Desenho dos dados do grafo", 2)
    for text in [
        "O dataset principal foi construído com cidades de Angola para respeitar o enunciado do Tema 2, que sugere campus universitário ou cidades de Angola. A escolha das cidades procura criar uma rede suficientemente conectada para permitir múltiplas alternativas de rota. Assim, o algoritmo tem de comparar caminhos e não apenas seguir uma ligação única.",
        "As 15 arestas foram distribuídas de forma a criar ligações entre litoral, interior, norte, sul e leste. Luanda liga-se a Malanje, Uíge, Cabinda e Benguela; Benguela liga-se a Huambo e Namibe; Huambo liga-se a Lubango, Menongue e Malanje; Saurimo liga-se a Malanje e Menongue. Esta organização cria caminhos alternativos e permite observar diferenças entre rotas directas e rotas acumuladas.",
        "Os pesos são tratados como valores aproximados para fins académicos. O objectivo não é construir um sistema cartográfico real, mas demonstrar correctamente a estrutura de dados e os algoritmos. Caso o projecto fosse evoluído para uso prático, seria necessário validar as distâncias com fontes geográficas oficiais.",
    ]:
        add_paragraph(doc, text)


def add_implementation_details_extra(doc):
    add_heading(doc, "5.5 Tratamento de caminhos inexistentes e robustez", 2)
    for text in [
        "Embora o grafo principal seja conectado, o código considera a possibilidade de não existir caminho entre origem e destino. Em Dijkstra, a função de reconstrução verifica se o caminho reconstruído começa realmente na origem. Caso contrário, devolve uma lista vazia. Esta verificação evita apresentar uma rota inválida ao utilizador.",
        "Em Floyd-Warshall, a matriz proximo usa None para indicar ausência de caminho directo ou reconstruível. Se a posição correspondente à origem e destino permanecer None, a função de reconstrução devolve uma lista vazia. Esta abordagem torna o código mais seguro para grafos futuros que possam não ser completamente conectados.",
        "A detecção de ciclos negativos também aumenta a robustez. Ainda que distâncias rodoviárias não sejam negativas, a implementação passa a estar preparada para alertar quando o grafo possui uma condição que invalida o conceito de menor caminho. Isto demonstra preocupação não apenas com o caso actual, mas com a generalidade do algoritmo.",
    ]:
        add_paragraph(doc, text)
    add_heading(doc, "5.6 Organização modular do código", 2)
    for text in [
        "A modularidade foi uma decisão importante. Separar a classe Grafo dos algoritmos impede dependências desnecessárias e torna possível reutilizar Dijkstra e Floyd-Warshall com qualquer grafo que implemente os métodos nos e vizinhos. Essa separação também facilitou a criação do modo cósmico, pois o algoritmo não precisou ser alterado.",
        "O módulo de visualização também é separado para que a aplicação possa calcular rotas mesmo quando as bibliotecas gráficas não estão instaladas. Se NetworkX ou Matplotlib estiverem ausentes, o sistema mostra uma mensagem orientando a instalação por meio de requirements.txt. Esse comportamento evita que uma falha de visualização impeça o uso dos algoritmos.",
        "O ficheiro gerar_captura.py foi criado para automatizar a produção de imagens para o relatório. Em vez de depender de capturas manuais, o estudante pode executar um comando e gerar uma imagem padronizada da rota. Isso melhora a consistência entre implementação, relatório e apresentação.",
    ]:
        add_paragraph(doc, text)


def add_results_interpretation_extra(doc):
    add_heading(doc, "7.3 Interpretação dos resultados obtidos", 2)
    for text in [
        "Os resultados mostram que Dijkstra foi aproximadamente dez vezes mais rápido que Floyd-Warshall no teste principal. Esta diferença é esperada porque Dijkstra resolve uma consulta de origem específica, enquanto Floyd-Warshall resolve simultaneamente todas as possíveis combinações de origem e destino.",
        "No entanto, esta comparação deve ser interpretada com cuidado. Se o utilizador pedir apenas uma rota, Dijkstra é claramente mais adequado. Mas se o sistema tiver de responder muitas consultas diferentes, Floyd-Warshall pode ser vantajoso depois do cálculo inicial, pois a matriz já contém as distâncias entre todos os pares.",
        "A memória aproximada também favorece Dijkstra no cenário testado. O algoritmo usa estruturas lineares, enquanto Floyd-Warshall usa matrizes. Em 10 nós, a diferença é pequena em termos absolutos; em 1.000 nós, uma matriz V x V teria um milhão de posições, tornando o impacto muito mais evidente.",
        "A igualdade dos caminhos encontrados é outro ponto relevante. Como Dijkstra e Floyd-Warshall seguem estratégias diferentes, a coincidência de resultados aumenta a confiança na correcção do programa. Esta validação cruzada é uma prática útil em trabalhos de algoritmos.",
    ]:
        add_paragraph(doc, text)


def add_presentation_guidance_section(doc):
    add_heading(doc, "9.2 Preparação para a defesa oral", 2)
    for text in [
        "Durante a defesa oral, é importante explicar primeiro a modelação do problema: cidades como nós, estradas como arestas e distâncias como pesos. Depois, deve-se mostrar que o grafo cumpre o requisito mínimo de 10 nós e 15 arestas.",
        "Em seguida, recomenda-se explicar Dijkstra usando a ideia de fila de prioridade e relaxamento. Uma forma clara é dizer que o algoritmo escolhe sempre a cidade com menor distância acumulada conhecida e tenta melhorar os caminhos para os seus vizinhos.",
        "Para Floyd-Warshall, a explicação deve destacar a programação dinâmica. O estudante pode dizer que o algoritmo pergunta, para cada par de cidades, se passar por uma terceira cidade melhora a distância. Ao repetir isso para todos os intermediários, obtém-se a matriz completa.",
        "Por fim, a comparação deve ser apresentada de forma crítica: Dijkstra é melhor para uma consulta individual; Floyd-Warshall é melhor para todas as rotas. Esta resposta mostra que o estudante não decorou apenas os algoritmos, mas compreende quando aplicar cada um.",
    ]:
        add_paragraph(doc, text)


def add_algorithm_trace_section(doc):
    add_heading(doc, "5.4 Exemplo de execução: Luanda para Menongue", 2)
    for text in [
        "Para ilustrar o funcionamento dos algoritmos, considera-se a consulta entre Luanda e Menongue. O resultado obtido pelo sistema foi a rota Luanda -> Malanje -> Huambo -> Menongue, com distância total de 1379 km. Esta rota é escolhida porque a soma dos pesos das suas arestas é menor do que alternativas que passam por Benguela, Lubango ou Saurimo.",
        "Em Dijkstra, Luanda inicia com distância zero e todas as outras cidades começam com infinito. As primeiras distâncias candidatas surgem a partir dos vizinhos directos de Luanda: Malanje, Uíge, Cabinda e Benguela. O algoritmo selecciona sempre a cidade com menor distância acumulada, relaxa as suas ligações e actualiza os predecessores quando encontra uma rota melhor.",
        "Durante o processamento, a distância até Huambo torna-se competitiva através de Malanje. Posteriormente, a ligação Huambo -> Menongue produz o custo total de 1379 km. O dicionário de predecessores permite reconstruir o caminho final no sentido inverso: Menongue veio de Huambo, Huambo veio de Malanje e Malanje veio de Luanda.",
        "Em Floyd-Warshall, o raciocínio é diferente. O algoritmo não parte apenas de Luanda; ele calcula a matriz completa. Quando Malanje e Huambo são considerados como intermediários, a distância entre Luanda e Menongue é melhorada. No final, a célula correspondente a Luanda e Menongue contém o mesmo valor encontrado por Dijkstra, confirmando a consistência entre os algoritmos.",
    ]:
        add_paragraph(doc, text)
    add_table(
        doc,
        ["Etapa", "Ideia principal", "Efeito na rota Luanda -> Menongue"],
        [
            ["Inicialização", "Origem com distância zero; restantes nós com infinito.", "Luanda passa a ser o ponto de partida."],
            ["Relaxamento", "Verificar se passar pelo nó actual melhora o custo.", "Malanje e Huambo tornam-se parte da melhor rota."],
            ["Predecessores", "Guardar o nó anterior de cada melhor distância.", "Permite reconstruir a sequência de cidades."],
            ["Matriz final", "Floyd-Warshall guarda todos os pares.", "A célula Luanda/Menongue confirma 1379 km."],
        ],
        [2.7, 6.0, 6.8],
    )


def add_validation_section(doc):
    add_heading(doc, "7.1 Metodologia de validação", 2)
    for text in [
        "A validação do sistema foi feita em três níveis: validação estrutural do grafo, validação algorítmica e validação experimental. A validação estrutural confirmou que o grafo principal possui exactamente 10 nós e 15 arestas, cumprindo o mínimo solicitado no enunciado. Também foi verificado que cada aresta possui um peso associado.",
        "A validação algorítmica comparou os resultados de Dijkstra e Floyd-Warshall para todos os pares de cidades. Esta verificação é importante porque os dois algoritmos usam estratégias diferentes. Se ambos produzem a mesma distância mínima para todos os pares, há uma evidência forte de que as implementações estão consistentes.",
        "A validação experimental mediu o tempo de execução e a memória aproximada das estruturas produzidas por cada algoritmo. Para reduzir o impacto de pequenas variações, cada teste foi repetido 100 vezes e foram registados valores médios, mínimos e máximos.",
        "Os tempos obtidos são muito pequenos porque o grafo possui apenas 10 nós. Portanto, a interpretação dos resultados não deve focar apenas os números absolutos, mas principalmente a tendência: Dijkstra faz menos trabalho para uma consulta individual, enquanto Floyd-Warshall calcula uma matriz completa e, por isso, tende a consumir mais tempo e memória.",
    ]:
        add_paragraph(doc, text)
    add_heading(doc, "7.2 Critérios de correcção usados nos testes", 2)
    for item in [
        "O grafo deve ter todos os nós acessíveis a partir das principais cidades de consulta.",
        "A distância calculada por Dijkstra deve coincidir com a distância correspondente na matriz de Floyd-Warshall.",
        "A reconstrução do caminho deve começar na origem e terminar no destino.",
        "A soma dos pesos das arestas do caminho reconstruído deve coincidir com a distância apresentada.",
        "A visualização deve destacar exactamente as arestas pertencentes à rota óptima.",
    ]:
        add_bullet(doc, item)


def add_ethics_and_originality_section(doc):
    add_heading(doc, "8.1 Originalidade, ética e uso responsável de ferramentas", 2)
    for text in [
        "O projecto foi desenvolvido com base nos requisitos do enunciado e adaptado ao contexto escolhido pelo estudante. O código está organizado em módulos próprios e os dados usados são sintéticos ou aproximados, não envolvendo dados pessoais reais. Esta escolha respeita as orientações éticas indicadas no documento da disciplina.",
        "As bibliotecas externas usadas, como NetworkX e Matplotlib, são ferramentas de apoio para visualização e manipulação gráfica. Os algoritmos principais, Dijkstra e Floyd-Warshall, foram implementados explicitamente no projecto, e não delegados a funções prontas de caminho mínimo de bibliotecas externas. Isto preserva o objectivo pedagógico da disciplina.",
        "O uso de assistente de inteligência artificial foi declarado nos anexos, conforme recomendado nas orientações. A ferramenta foi usada como apoio à organização, revisão textual, verificação de requisitos e melhoria da apresentação. A responsabilidade pela compreensão do código, validação dos resultados e defesa oral permanece do estudante.",
    ]:
        add_paragraph(doc, text)


def add_future_work_section(doc):
    add_heading(doc, "9.1 Recomendações de melhoria", 2)
    for text in [
        "Uma melhoria natural seria transformar a interface de consola numa aplicação web ou desktop. Isso permitiria seleccionar origem e destino por caixas de escolha, visualizar resultados em painéis e tornar a experiência mais acessível para utilizadores sem familiaridade com terminal.",
        "Outra melhoria seria integrar dados reais de mapas. As distâncias poderiam ser obtidas de fontes geográficas públicas e actualizadas automaticamente. Com isso, o sistema deixaria de ser apenas demonstrativo e aproximar-se-ia de uma aplicação real de planeamento de rotas.",
        "Também seria interessante permitir a importação de grafos a partir de ficheiros CSV ou JSON. Dessa forma, o utilizador poderia testar diferentes redes sem modificar o código-fonte. Esta melhoria aumentaria a reutilização do sistema em outros cenários académicos.",
        "Por fim, a visualização poderia incluir animação passo a passo dos algoritmos. No caso de Dijkstra, seria possível mostrar a ordem em que os nós são visitados e as actualizações das distâncias. No caso de Floyd-Warshall, seria possível mostrar a evolução da matriz a cada intermediário considerado.",
    ]:
        add_paragraph(doc, text)


def configure_document(doc):
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    normal.font.size = Pt(11)


def build_report():
    doc = Document(TEMPLATE)
    configure_document(doc)
    clear_body_after_cover(doc)

    add_page_break(doc)
    add_heading(doc, "Índice de conteúdos", 1)
    for item in [
        "1. Introdução e justificação do tema",
        "2. Objectivos do trabalho",
        "3. Enquadramento teórico",
        "4. Desenho do sistema",
        "5. Implementação",
        "6. Visualização gráfica",
        "7. Resultados e análise experimental",
        "8. Comparação crítica entre Dijkstra e Floyd-Warshall",
        "9. Conclusões e recomendações",
        "10. Referências bibliográficas",
        "11. Anexos",
    ]:
        add_paragraph(doc, item, justify=False)
    add_paragraph(
        doc,
        "Nota: no Microsoft Word, o índice pode ser substituído por um índice automático se o docente exigir paginação automática.",
        italic=True,
        size=9,
        color="4B5563",
        justify=False,
    )

    add_page_break(doc)
    add_heading(doc, "1. Introdução e justificação do tema", 1)
    for text in [
        "O presente relatório descreve a concepção, implementação e avaliação de um simulador de rotas óptimas usando grafos ponderados. O trabalho corresponde ao Tema 2 da disciplina Estrutura de Dados e Algoritmos II, cujo foco é a modelação de uma rede de cidades ou edifícios como um grafo e a aplicação dos algoritmos de Dijkstra e Floyd-Warshall para determinar caminhos de menor custo.",
        "A escolha de uma rede de cidades de Angola permite relacionar os conceitos abstractos de grafos com um cenário compreensível e próximo da realidade nacional. Cada cidade é modelada como um nó, cada ligação entre cidades é modelada como uma aresta, e cada peso representa a distância aproximada entre duas cidades. Assim, o problema computacional deixa de ser apenas teórico e passa a representar uma situação prática de planeamento de rotas.",
        "O sistema desenvolvido permite ao utilizador seleccionar um nó de origem e um nó de destino, calcular a rota mais curta com Dijkstra, calcular a matriz de distâncias mínimas entre todos os pares com Floyd-Warshall, comparar o desempenho dos dois algoritmos e visualizar graficamente a rota óptima encontrada. O projecto inclui ainda um modo visual adicional com rotas cósmicas, usado apenas como extensão criativa para demonstrar que a mesma estrutura algorítmica pode ser aplicada a qualquer rede ponderada.",
        "A relevância do tema está ligada ao facto de problemas de caminho mínimo surgirem em diversas áreas da computação: redes de transporte, sistemas de navegação, redes de telecomunicações, planeamento logístico, jogos, robótica e análise de infra-estruturas. Dominar estes algoritmos permite compreender como sistemas reais tomam decisões eficientes em estruturas conectadas.",
    ]:
        add_paragraph(doc, text)

    add_heading(doc, "2. Objectivos do trabalho", 1)
    add_heading(doc, "2.1 Objectivo geral", 2)
    add_paragraph(doc, "Desenvolver uma aplicação funcional que modele uma rede de cidades de Angola como um grafo ponderado e aplique os algoritmos de Dijkstra e Floyd-Warshall para encontrar e comparar rotas de menor custo.")
    add_heading(doc, "2.2 Objectivos específicos", 2)
    for item in [
        "Representar uma rede com pelo menos 10 nós e 15 arestas ponderadas.",
        "Implementar uma estrutura de grafo baseada em lista de adjacência.",
        "Implementar o algoritmo de Dijkstra usando fila de prioridade.",
        "Implementar o algoritmo de Floyd-Warshall usando matriz de distâncias e programação dinâmica.",
        "Permitir a selecção de origem e destino por meio de interface de consola.",
        "Gerar visualização gráfica do grafo com destaque para a rota óptima.",
        "Comparar os algoritmos quanto a tempo de execução, memória, complexidade e casos de uso.",
        "Produzir evidências de funcionamento por meio de capturas, tabelas e análise crítica.",
    ]:
        add_bullet(doc, item)
    add_requirement_mapping(doc)

    add_page_break(doc)
    add_heading(doc, "3. Enquadramento teórico", 1)
    add_heading(doc, "3.1 Grafos", 2)
    for text in [
        "Um grafo é uma estrutura de dados composta por um conjunto de vértices, também chamados nós, e um conjunto de arestas que representam ligações entre esses vértices. No contexto deste projecto, os nós representam cidades e as arestas representam ligações possíveis entre essas cidades. Esta estrutura é especialmente adequada para modelar redes, uma vez que permite representar relações de conectividade de forma clara e computacionalmente manipulável.",
        "Os grafos podem ser dirigidos ou não dirigidos. Num grafo dirigido, cada aresta possui sentido, ou seja, uma ligação de A para B não implica necessariamente uma ligação de B para A. Num grafo não dirigido, a ligação é bidireccional. A rede principal do projecto foi modelada como grafo não dirigido, pois uma estrada entre duas cidades pode ser considerada percorrível nos dois sentidos para fins de simulação.",
        "Os grafos também podem ser ponderados ou não ponderados. Num grafo ponderado, cada aresta possui um valor associado, normalmente chamado peso ou custo. Esse peso pode representar distância, tempo, preço, risco ou qualquer métrica que se pretenda minimizar. Neste trabalho, o peso representa a distância aproximada em quilómetros entre duas cidades.",
    ]:
        add_paragraph(doc, text)

    add_heading(doc, "3.2 Lista de adjacência e matriz de adjacência", 2)
    for text in [
        "A lista de adjacência é uma forma de representação em que cada nó guarda a lista dos seus vizinhos e os respectivos pesos. Esta abordagem é eficiente para grafos esparsos, isto é, grafos nos quais o número de arestas é relativamente pequeno em comparação com o número máximo possível de ligações. Como a rede usada no projecto possui 10 nós e 15 arestas, a lista de adjacência é adequada e evita armazenar muitas posições vazias.",
        "A matriz de adjacência, por outro lado, representa as ligações por meio de uma tabela quadrada de dimensão V por V, onde V é o número de vértices. Cada posição da matriz indica o custo da ligação entre dois nós, ou infinito quando não existe ligação directa. Embora use mais memória, esta representação é útil para algoritmos que precisam considerar todos os pares de vértices, como Floyd-Warshall.",
        "O projecto utiliza as duas ideias: a estrutura base do grafo é implementada como lista de adjacência no ficheiro grafo.py, enquanto o algoritmo de Floyd-Warshall constrói internamente uma matriz de distâncias mínimas para processar todos os pares de cidades.",
    ]:
        add_paragraph(doc, text)

    add_table(
        doc,
        ["Representação", "Vantagens", "Limitações", "Uso no projecto"],
        [
            ["Lista de adjacência", "Menor consumo de memória em grafos esparsos; acesso directo aos vizinhos.", "Menos directa para consultar todos os pares.", "Estrutura principal da classe Grafo."],
            ["Matriz de adjacência", "Consulta directa por índices; adequada para programação dinâmica.", "Consome O(V²) memória.", "Base do Floyd-Warshall."],
        ],
        [3.2, 5.0, 4.2, 4.2],
    )

    add_heading(doc, "3.3 Algoritmo de Dijkstra", 2)
    for text in [
        "O algoritmo de Dijkstra resolve o problema de caminhos mínimos a partir de uma única origem em grafos com pesos não negativos. A ideia central consiste em manter a menor distância conhecida até cada nó e expandir sempre o nó ainda não processado com menor distância acumulada. Para melhorar a eficiência desta escolha, usa-se uma fila de prioridade baseada em heap.",
        "No projecto, a fila de prioridade é implementada com o módulo heapq da linguagem Python. O heap guarda pares no formato distância actual e cidade. Em cada iteração, o algoritmo remove o elemento de menor distância, verifica os vizinhos da cidade actual e tenta melhorar as distâncias conhecidas por meio do processo chamado relaxamento.",
        "O relaxamento de uma aresta ocorre quando o caminho até um vizinho passando pelo nó actual é menor que a melhor distância conhecida anteriormente. Quando isso acontece, a distância é actualizada e o nó anterior é guardado para permitir a reconstrução do caminho final.",
        "A complexidade temporal do algoritmo, usando heap, é O((V + E) log V), onde V representa o número de vértices e E o número de arestas. A complexidade espacial é O(V), considerando os dicionários de distâncias, predecessores e visitados. Esta eficiência torna Dijkstra uma excelente escolha quando o utilizador deseja consultar uma rota específica a partir de uma origem.",
    ]:
        add_paragraph(doc, text)
    add_code_block(
        doc,
        """
distancias = {no: infinito para cada no}
distancias[origem] = 0
fila = [(0, origem)]

enquanto fila nao estiver vazia:
    distancia_atual, cidade_atual = remover_menor(fila)
    para cada vizinho de cidade_atual:
        distancia_candidata = distancia_atual + peso
        se distancia_candidata < distancias[vizinho]:
            actualizar distancia e predecessor
        """,
    )
    add_caption(doc, "Figura 1 - Pseudocódigo simplificado do algoritmo de Dijkstra.")

    add_heading(doc, "3.4 Algoritmo de Floyd-Warshall", 2)
    for text in [
        "O algoritmo de Floyd-Warshall resolve o problema dos caminhos mínimos entre todos os pares de vértices. Diferente de Dijkstra, que parte de uma origem, Floyd-Warshall calcula uma matriz completa de distâncias mínimas. A técnica utilizada é programação dinâmica, na qual o algoritmo verifica progressivamente se a passagem por um vértice intermediário melhora a distância entre dois outros vértices.",
        "O funcionamento baseia-se em três ciclos aninhados. Para cada nó intermediário k, o algoritmo testa todos os pares i e j. Se a distância de i até k somada à distância de k até j for menor que a distância actual de i até j, a matriz é actualizada. Desta forma, após considerar todos os intermediários, a matriz contém a menor distância entre qualquer par de nós.",
        "A complexidade temporal é O(V³), pois há três ciclos dependentes do número de vértices. A complexidade espacial é O(V²), devido à matriz de distâncias e à matriz auxiliar usada para reconstruir caminhos. Apesar de ser mais pesado que Dijkstra em grafos grandes, Floyd-Warshall é muito útil quando a aplicação precisa consultar repetidamente distâncias entre muitos pares de nós.",
        "O algoritmo também permite detectar ciclos negativos. Ao final do processamento, se algum valor da diagonal principal da matriz for menor que zero, isso indica que existe um ciclo negativo alcançável. No projecto, essa verificação foi implementada, embora o grafo de cidades use apenas pesos positivos.",
    ]:
        add_paragraph(doc, text)
    add_code_block(
        doc,
        """
para k em vertices:
    para i em vertices:
        para j em vertices:
            se dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]
                proximo[i][j] = proximo[i][k]
        """,
    )
    add_caption(doc, "Figura 2 - Pseudocódigo simplificado do algoritmo de Floyd-Warshall.")
    add_problem_model_section(doc)
    add_weight_interpretation_section(doc)
    add_literature_foundation_section(doc)
    add_complexity_deep_dive(doc)

    add_page_break(doc)
    add_heading(doc, "4. Desenho do sistema", 1)
    for text in [
        "O sistema foi organizado em módulos para separar responsabilidades e facilitar a manutenção. Esta divisão permite que a estrutura do grafo, os algoritmos, a visualização e a interface sejam compreendidos isoladamente, sem misturar toda a lógica num único ficheiro.",
        "A arquitectura adoptada é simples e adequada ao objectivo académico do trabalho. O ficheiro main.py funciona como ponto de entrada e controla a interacção com o utilizador. Os ficheiros dijkstra.py e floyd_warshall.py implementam os algoritmos. O ficheiro grafo.py contém a estrutura de dados e os datasets. O ficheiro visualizacao.py transforma o grafo em uma representação gráfica usando NetworkX e Matplotlib.",
    ]:
        add_paragraph(doc, text)
    add_code_block(
        doc,
        """
Utilizador
   |
   v
main.py
   |
   +--> grafo.py
   +--> dijkstra.py
   +--> floyd_warshall.py
   +--> visualizacao.py
   +--> gerar_captura.py
        """,
    )
    add_caption(doc, "Figura 3 - Arquitectura lógica do sistema.")
    add_table(
        doc,
        ["Ficheiro", "Responsabilidade principal"],
        [
            ["grafo.py", "Define a classe Grafo, adiciona nós/arestas e cria os datasets de Angola e cósmico."],
            ["dijkstra.py", "Implementa Dijkstra e reconstrói o caminho a partir dos predecessores."],
            ["floyd_warshall.py", "Implementa Floyd-Warshall, matriz de caminhos e detecção de ciclos negativos."],
            ["visualizacao.py", "Desenha o grafo, destaca a rota óptima e exporta imagens."],
            ["main.py", "Apresenta menus, recebe origem/destino e mostra resultados comparativos."],
            ["gerar_captura.py", "Gera imagens PNG das rotas para anexar ao relatório."],
        ],
        [4.2, 11.8],
    )

    add_heading(doc, "4.1 Decisões de desenho", 2)
    for item in [
        "Usar Python por ser uma linguagem clara, expressiva e adequada ao ensino de algoritmos.",
        "Representar o grafo por lista de adjacência para manter a estrutura simples e eficiente.",
        "Usar heapq em Dijkstra para respeitar a abordagem de fila de prioridade.",
        "Separar a visualização num módulo próprio para não misturar interface gráfica com lógica algorítmica.",
        "Adicionar um dataset cósmico apenas como extensão criativa, mantendo Angola como dataset principal de avaliação.",
    ]:
        add_bullet(doc, item)
    add_tools_and_reproducibility_section(doc)
    add_user_flow_section(doc)
    add_data_design_section(doc)

    add_page_break(doc)
    add_heading(doc, "5. Implementação", 1)
    add_heading(doc, "5.1 Classe Grafo", 2)
    for text in [
        "A classe Grafo usa um dicionário chamado adjacencia. Cada chave do dicionário representa um nó e cada valor é uma lista de pares compostos por vizinho e peso. Quando uma aresta é adicionada, o método adicionar_aresta insere a ligação nos dois sentidos, pois o grafo principal é não dirigido.",
        "A função criar_grafo_angola constrói o dataset principal do projecto. Foram usadas 10 cidades: Lubango, Benguela, Luanda, Huambo, Namibe, Malanje, Uíge, Cabinda, Saurimo e Menongue. O grafo possui 15 ligações ponderadas, cumprindo o requisito mínimo indicado nas orientações do trabalho.",
    ]:
        add_paragraph(doc, text)
    add_code_block(
        doc,
        """
def adicionar_aresta(self, cidade1, cidade2, distancia):
    self.adjacencia[cidade1].append((cidade2, distancia))
    self.adjacencia[cidade2].append((cidade1, distancia))
        """,
    )
    add_heading(doc, "5.2 Implementação de Dijkstra", 2)
    for text in [
        "A função dijkstra inicializa todas as distâncias com infinito e define a distância da origem como zero. Em seguida, cria uma fila de prioridade contendo a origem. A cada iteração, retira da fila a cidade com menor distância acumulada e processa os seus vizinhos.",
        "O dicionário anteriores guarda de onde o algoritmo veio para chegar a cada cidade. Esta informação não é necessária para calcular apenas a distância, mas é essencial para reconstruir o caminho apresentado ao utilizador. Assim, o sistema não mostra apenas o custo final, mas também a sequência de cidades percorridas.",
    ]:
        add_paragraph(doc, text)
    add_heading(doc, "5.3 Implementação de Floyd-Warshall", 2)
    for text in [
        "A função floyd_warshall começa por obter a lista de nós e criar um mapeamento entre nomes de cidades e índices numéricos. Depois, inicializa a matriz de distâncias com infinito, define zero na diagonal principal e preenche a matriz com os pesos das arestas existentes.",
        "A matriz proximo é usada para reconstruir caminhos. Quando uma distância é melhorada passando por um intermediário, a matriz proximo também é actualizada. No final, a função reconstruir_caminho_fw usa esta matriz para produzir a sequência de nós entre origem e destino.",
        "Após os três ciclos principais, o algoritmo verifica a diagonal da matriz. Se algum valor dist[i][i] for negativo, então existe um ciclo negativo. Esta verificação aumenta a robustez da implementação e demonstra domínio teórico do algoritmo.",
    ]:
        add_paragraph(doc, text)
    add_algorithm_trace_section(doc)
    add_implementation_details_extra(doc)

    add_page_break(doc)
    add_heading(doc, "6. Interface e visualização gráfica", 1)
    for text in [
        "A interface principal é baseada em consola. O utilizador escolhe primeiro o mapa activo: cidades de Angola ou rotas cósmicas. Para a avaliação formal, o modo recomendado é o de Angola, pois corresponde directamente às orientações do tema. O modo cósmico foi mantido como demonstração criativa da generalidade do modelo de grafos.",
        "O menu permite executar Dijkstra, visualizar a matriz de Floyd-Warshall, comparar os algoritmos ou trocar o mapa activo. Em cada consulta, o utilizador selecciona a origem e o destino a partir de uma lista numerada, o que reduz a possibilidade de erros de digitação.",
        "A visualização gráfica foi construída com NetworkX e Matplotlib. As arestas normais aparecem com cor discreta, enquanto a rota óptima é destacada com uma cor mais forte. A origem, o destino e os nós intermediários possuem cores diferentes. A visualização inclui ainda um painel com origem, destino, custo total, número de paragens e sequência da rota.",
    ]:
        add_paragraph(doc, text)
    if CAPTURA.exists():
        doc.add_picture(str(CAPTURA), width=Inches(6.2))
        add_caption(doc, "Figura 4 - Visualização da rota óptima entre Luanda e Menongue.")
    add_heading(doc, "6.1 Extensão criativa: rotas cósmicas", 2)
    add_paragraph(doc, "O modo cósmico usa planetas, estrelas e buracos negros como nós de um grafo ponderado. As arestas representam corredores ou custos hipotéticos de deslocação. Esta extensão não substitui o dataset principal de Angola; ela apenas demonstra que os algoritmos implementados são independentes do domínio e funcionam com qualquer rede ponderada.")

    add_page_break(doc)
    add_heading(doc, "7. Resultados e análise experimental", 1)
    add_paragraph(doc, "Os testes foram executados com 100 repetições para cada algoritmo, usando a rota Luanda -> Menongue no dataset de Angola. O objectivo foi observar se os algoritmos produzem o mesmo caminho mínimo e comparar tempo médio, tempo mínimo, tempo máximo e memória aproximada usada pelas estruturas de resultado.")
    add_table(
        doc,
        ["Métrica", "Dijkstra", "Floyd-Warshall"],
        [
            ["Origem", "Luanda", "Luanda"],
            ["Destino", "Menongue", "Menongue"],
            ["Caminho", "Luanda -> Malanje -> Huambo -> Menongue", "Luanda -> Malanje -> Huambo -> Menongue"],
            ["Distância total", "1379 km", "1379 km"],
            ["Tempo médio", "0.02018 ms", "0.20486 ms"],
            ["Tempo mínimo", "0.01050 ms", "0.13290 ms"],
            ["Tempo máximo", "0.07960 ms", "0.60390 ms"],
            ["Memória aproximada", "1.75 KB", "5.55 KB"],
        ],
        [4.6, 5.2, 5.2],
    )
    for text in [
        "Os dois algoritmos encontraram o mesmo caminho e a mesma distância total. Este resultado confirma a consistência das implementações para o grafo testado. A rota encontrada passa por Malanje e Huambo antes de chegar a Menongue, totalizando 1379 km.",
        "Dijkstra apresentou menor tempo médio porque calcula rotas a partir de uma origem específica e explora apenas as ligações necessárias para determinar as menores distâncias a partir dessa origem. Floyd-Warshall, por outro lado, calcula todas as distâncias entre todos os pares, o que exige mais trabalho mesmo quando o utilizador deseja apenas uma rota específica.",
        "A diferença de memória também é coerente com a teoria. Dijkstra guarda dicionários relacionados aos nós, enquanto Floyd-Warshall mantém matrizes de dimensão V por V. Mesmo num grafo pequeno, a matriz já usa mais memória; em grafos grandes, esta diferença torna-se muito mais significativa.",
        "Apesar de ser mais lento neste teste, Floyd-Warshall não deve ser considerado inferior. O algoritmo oferece uma vantagem importante quando a aplicação precisa responder muitas consultas entre diferentes pares de nós, pois após o cálculo inicial a matriz contém todas as distâncias mínimas.",
    ]:
        add_paragraph(doc, text)
    add_validation_section(doc)
    add_results_interpretation_extra(doc)

    add_heading(doc, "7.4 Resultados do modo cósmico", 2)
    add_table(
        doc,
        ["Métrica", "Dijkstra", "Floyd-Warshall"],
        [
            ["Origem", "Earth", "Earth"],
            ["Destino", "Sagittarius A*", "Sagittarius A*"],
            ["Caminho", "Earth -> Jupiter -> Sirius -> Betelgeuse -> Cygnus X-1 -> Sagittarius A*", "Earth -> Jupiter -> Sirius -> Betelgeuse -> Cygnus X-1 -> Sagittarius A*"],
            ["Custo total", "34490 UC", "34490 UC"],
            ["Tempo médio", "0.02619 ms", "0.23002 ms"],
            ["Memória aproximada", "1.77 KB", "5.67 KB"],
        ],
        [4.6, 5.2, 5.2],
    )
    add_paragraph(doc, "O modo cósmico reforça que a implementação não depende especificamente de cidades. Desde que existam nós, arestas e pesos, os algoritmos conseguem calcular caminhos mínimos. Ainda assim, para efeitos de avaliação, a análise principal permanece centrada no grafo de Angola.")

    add_page_break(doc)
    add_heading(doc, "8. Comparação crítica entre Dijkstra e Floyd-Warshall", 1)
    add_table(
        doc,
        ["Critério", "Dijkstra", "Floyd-Warshall"],
        [
            ["Tipo de problema", "Uma origem para vários destinos.", "Todos os pares de nós."],
            ["Estrutura usada", "Lista de adjacência e heap.", "Matriz de distâncias."],
            ["Complexidade temporal", "O((V + E) log V).", "O(V³)."],
            ["Complexidade espacial", "O(V).", "O(V²)."],
            ["Pesos negativos", "Não suporta pesos negativos.", "Pode lidar com pesos negativos se não houver ciclo negativo."],
            ["Melhor uso", "Consulta individual de rota.", "Pré-processamento de todas as rotas."],
        ],
        [3.5, 5.9, 5.9],
    )
    for text in [
        "Dijkstra é a escolha mais adequada quando o problema consiste em encontrar uma rota óptima a partir de uma origem específica. Num sistema de navegação em que o utilizador selecciona uma cidade de partida e uma cidade de chegada, Dijkstra responde de forma eficiente e com baixo consumo de memória.",
        "Floyd-Warshall é mais adequado quando o sistema precisa conhecer previamente a distância mínima entre todos os pares de nós. Por exemplo, se uma aplicação tiver de responder consultas repetidas entre muitas cidades diferentes, pode valer a pena calcular a matriz uma vez e depois reutilizá-la.",
        "Em termos de análise crítica, a escolha do algoritmo depende do contexto. Não existe um algoritmo universalmente melhor; existe o algoritmo mais apropriado para o tipo de consulta, o tamanho do grafo, a densidade das arestas e a necessidade de responder uma ou várias perguntas.",
    ]:
        add_paragraph(doc, text)
    add_ethics_and_originality_section(doc)

    add_heading(doc, "8.2 Limitações identificadas", 2)
    for item in [
        "As distâncias usadas são aproximadas e servem para demonstração académica.",
        "A interface é de consola, o que limita a experiência de utilizador em comparação com uma interface web ou desktop.",
        "O grafo tem dimensão pequena, adequada ao enunciado, mas insuficiente para estudar desempenho em larga escala.",
        "O modo cósmico é criativo, mas não deve substituir o dataset principal exigido pelo tema.",
    ]:
        add_bullet(doc, item)

    add_page_break(doc)
    add_heading(doc, "9. Conclusões e recomendações", 1)
    for text in [
        "O trabalho desenvolvido cumpre os requisitos funcionais do Tema 2. Foi implementado um grafo ponderado com 10 nós e 15 arestas, representando cidades de Angola. O sistema inclui Dijkstra para consulta de rota mais curta entre origem e destino, Floyd-Warshall para cálculo da matriz de distâncias mínimas entre todos os pares, visualização gráfica da rota óptima e interface de selecção de nós.",
        "Os resultados experimentais mostram coerência entre teoria e prática. Dijkstra foi mais rápido e usou menos memória na consulta individual, enquanto Floyd-Warshall calculou mais informação e exigiu maior custo computacional. Essa diferença confirma a análise de complexidade esperada.",
        "A implementação modular facilita a manutenção e a explicação durante a defesa oral. Cada ficheiro tem responsabilidade clara, o que permite demonstrar a relação entre estrutura de dados, algoritmo, interface e visualização.",
        "Como trabalho futuro, recomenda-se desenvolver uma interface gráfica ou web, usar dados geográficos reais, permitir importação de grafos a partir de ficheiros externos, animar passo a passo os algoritmos e ampliar os testes para grafos maiores.",
    ]:
        add_paragraph(doc, text)
    add_future_work_section(doc)
    add_presentation_guidance_section(doc)

    add_heading(doc, "10. Referências bibliográficas", 1)
    refs = [
        "Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). Introduction to Algorithms (4.ª ed.). MIT Press.",
        "Sedgewick, R., & Wayne, K. (2011). Algorithms (4.ª ed.). Addison-Wesley.",
        "Python Software Foundation. (2026). heapq - Heap queue algorithm. https://docs.python.org/3/library/heapq.html",
        "Python Software Foundation. (2026). time - Time access and conversions. https://docs.python.org/3/library/time.html",
        "NetworkX Developers. (2026). Graph - Undirected graphs with self loops. https://networkx.org/documentation/stable/reference/classes/graph.html",
        "NetworkX Developers. (2026). Drawing. https://networkx.org/documentation/stable/reference/drawing.html",
        "Matplotlib Developers. (2026). matplotlib.pyplot.savefig. https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html",
        "CP-Algorithms. (n.d.). Dijkstra - finding shortest paths from given vertex. https://cp-algorithms.com/graph/dijkstra.html",
    ]
    for ref in refs:
        add_paragraph(doc, ref, justify=False)

    add_page_break(doc)
    add_heading(doc, "11. Anexos", 1)
    add_heading(doc, "Anexo A - Dados de teste", 2)
    add_paragraph(doc, "O grafo principal contém as seguintes cidades: Lubango, Benguela, Luanda, Huambo, Namibe, Malanje, Uíge, Cabinda, Saurimo e Menongue. As ligações são ponderadas por distâncias aproximadas em quilómetros.")
    add_table(
        doc,
        ["Origem", "Destino", "Peso"],
        [
            ["Luanda", "Malanje", "379 km"],
            ["Luanda", "Uíge", "354 km"],
            ["Luanda", "Cabinda", "594 km"],
            ["Luanda", "Benguela", "600 km"],
            ["Uíge", "Cabinda", "450 km"],
            ["Uíge", "Malanje", "320 km"],
            ["Malanje", "Saurimo", "740 km"],
            ["Benguela", "Huambo", "250 km"],
            ["Benguela", "Namibe", "300 km"],
            ["Huambo", "Lubango", "250 km"],
            ["Huambo", "Menongue", "540 km"],
            ["Huambo", "Malanje", "460 km"],
            ["Lubango", "Namibe", "210 km"],
            ["Lubango", "Menongue", "490 km"],
            ["Saurimo", "Menongue", "680 km"],
        ],
        [5.0, 5.0, 4.0],
    )
    add_heading(doc, "Anexo B - Fragmentos de código", 2)
    add_code_block(
        doc,
        """
# Dijkstra: relaxamento da aresta
distancia_candidata = distancia_atual + peso
if distancia_candidata < distancias[vizinho]:
    distancias[vizinho] = distancia_candidata
    anteriores[vizinho] = cidade_atual
    heapq.heappush(fila, (distancia_candidata, vizinho))

# Floyd-Warshall: actualizacao por intermediario
if dist[i][k] + dist[k][j] < dist[i][j]:
    dist[i][j] = dist[i][k] + dist[k][j]
    proximo[i][j] = proximo[i][k]
        """,
    )
    add_heading(doc, "Anexo C - Declaração de uso de IA", 2)
    add_paragraph(doc, "Durante a preparação do projecto foi utilizado um assistente de inteligência artificial para apoio na organização do código, revisão de requisitos, estruturação do relatório e melhoria da clareza textual. O estudante manteve responsabilidade pela compreensão, validação, adaptação e defesa do conteúdo entregue.")

    doc.core_properties.title = "Simulador de Rotas Optimas usando Grafos"
    doc.core_properties.author = "Silvestre Dourado T. Tchimuhenguele"
    doc.save(OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    print(build_report())
