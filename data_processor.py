#
#   data_processor.py:
#
#   O código presente tem como finalidade construir o grafo de relações entre os políticos da
#   Câmara dos Deputados, a partir dos arquivos de texto gerados pelo data_generator.py, com o
#   devido processamento e filtragem dos dados, de acordo com o especificado pelo usuário.
#

import os
from networkx import Graph

#Cria um dicionário com os dados dos políticos a partir do respectivo arquivo de texto,
#do ano especificado:
def open_politicians(year):
    local = os.path.dirname(os.path.abspath(__file__))
    os.chdir(local)
    os.chdir("datasets")
    file = open(f"politicians{year}.csv", "rt", encoding="utf-8")
    politicians = dict()
    for l in file:
        l = l.split(";")
        politicians.update({l[0]:{"party":l[1].upper(), "votes":int(l[2])}})
    file.close()
    os.chdir(local)
    return politicians

#Cria um dicionário com as adjacências entre políticos a partir do respectivo arquivo de texto,
#do ano especificado:
def open_adjacencies(year):
    local = os.path.dirname(os.path.abspath(__file__))
    os.chdir(local)
    os.chdir("datasets")
    file = open(f"graph{year}.csv", "rt", encoding="utf-8")
    adjacencies = dict()
    for l in file:
        l = l.split(";")
        if l[0] not in adjacencies:
            adjacencies[l[0]] = dict()
        adjacencies[l[0]].update({l[1]:int(l[2])})
    file.close()
    os.chdir(local)
    return adjacencies

#Constroi o grafo de relações entre os políticos a partir do dicionário de adjacencias:
def make_graph(politicians ,adjacencies):
    graph = Graph()
    for p in politicians:
        graph.add_node(p, party = politicians[p]["party"], votes = politicians[p]["votes"])
    for n in adjacencies:
        for a in adjacencies[n]:
            graph.add_edge(n, a, weight = adjacencies[n][a])
    return graph

#Normaliza os pesos das arestas do grafo, dividindo-os pelo menor número de votos entre
#os dois políticos que a aresta conecta:
def normalization(graph):
    new_graph = Graph(graph)
    links = list(new_graph.edges())
    for l in links:
        new_graph[l[0]][l[1]]["weight"] /= min(new_graph.nodes[l[0]]["votes"], new_graph.nodes[l[1]]["votes"])
    return new_graph

#Filtra o grafo, removendo os nós que não pertencem aos partidos especificados:
def filtering_by_party(graph, parties):
    new_graph = Graph(graph)
    if len(parties) > 0:
        for n in list(new_graph.nodes()):
            if new_graph.nodes[n]["party"] not in parties:
                new_graph.remove_node(n)
    if new_graph.number_of_nodes() == 0:
        new_graph.add_node("Nenhum político encontrado!", party="N/A", votes=None)
    return new_graph

#Filtra o grafo, removendo as arestas cujo peso é menor que o limite especificado:
def filtering_by_threshold(graph, threshold):
    new_graph = Graph(graph)
    if threshold > 0:
        for l in list(new_graph.edges()):
            if new_graph[l[0]][l[1]]["weight"] < threshold: new_graph.remove_edge(l[0], l[1])
        aux = list()
        for n in new_graph.nodes():
            if new_graph.degree(n) == 0: aux.append(n)
        new_graph.remove_nodes_from(aux)
        if new_graph.number_of_nodes() == 0:
            new_graph.add_node("Nenhum político encontrado!", party="N/A", votes=None)
    return new_graph

#Inverte os pesos das arestas do grafo:
def weight_inversion(graph):
    new_graph = Graph(graph)
    for l in list(new_graph.edges()):
        new_graph[l[0]][l[1]]["weight"] = 1 - new_graph[l[0]][l[1]]["weight"]
    return new_graph

#Combina as funções anteriores para gerar o grafo com o devido processamento e filtragem dos dados:
def process(year, parties, threshold):
    politicians = open_politicians(year)
    adjacencies = open_adjacencies(year)
    graph0 = make_graph(politicians, adjacencies)
    graph0 = normalization(graph0)
    graph0 = filtering_by_party(graph0, parties)
    graph1 = filtering_by_threshold(graph0, threshold)
    graph2 = weight_inversion(graph1)
    return graph0, graph1, graph2
