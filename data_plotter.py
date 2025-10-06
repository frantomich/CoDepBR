#
#   data_plotter.py:
#
#   O código presente tem como finalidade realizar a plotagem dos dados
#   obtidos a partir do grafo construído pelo data_processor.py, gerando
#   os gráficos e figuras necessários para a exibição dos resultados.
#

import random
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as Canvas

def plot_graph(graph):

    # Plotagem do Grafo - Plotagem visual do grafo

    # Colore o grafo de acordo com o partido de cada deputado
    color_map = dict()
    node_colors = list()
    for n in graph.nodes():
        if graph.nodes[n]["party"] not in color_map:
            color_map[graph.nodes[n]["party"]] = tuple()
        while len(color_map[graph.nodes[n]["party"]]) == 0:
            color = (random.randint(0, 255) / 255, random.randint(0, 255) / 255, random.randint(0, 255) / 255)
            if color not in list(color_map.values()):
                color_map[graph.nodes[n]["party"]] = color
        node_colors.append(color_map[graph.nodes[n]["party"]])
    color_map = dict(sorted(color_map.items()))
    
    # Plota o grafo
    figure = Canvas(plt.figure())
    plt.title('Relações entre Deputados')
    positions = nx.spring_layout(graph)
    nx.draw(graph, positions, node_size=100, node_color=node_colors, width=1, with_labels=True, font_size=10)
    for party, color in color_map.items():
        plt.scatter(list(), list(), c=[color], label=party)
    plt.legend()
    figure.draw()
    return figure

def plot_centrality(graph):

    #Centralidade Métrica e Gráfico de Centralidade - Calcular a centralidade de betweenness
    centralidade = nx.betweenness_centrality(graph)
    centralidade = sorted(centralidade.items(), key=lambda x: x[1])
    keys, values = zip(*centralidade)

    # Concatena o nome do deputado com o seu respectivo partido
    keys = list(keys)
    for i in range(len(keys)):
            keys[i] += " (" + graph.nodes[keys[i]]['party'] + ")"

    # Plotar o gráfico de centralidade
    figure = Canvas(plt.figure())
    plt.title('Centralidade dos Deputados')
    plt.bar(keys, values, align='center')
    plt.xticks(rotation=45, ha="right", fontsize=6)
    plt.xlabel('Deputados')
    plt.ylabel('Centralidade')
    plt.tight_layout()
    figure.draw()
    return figure

def plot_heatmap(graph):

    # Heatmap - Correlação entre os deputados, usando os valores normalizados do grafo

    # Criar matriz de correlação
    deputados = sorted(list(graph.nodes))
    correlacao = np.zeros((len(deputados), len(deputados)))
    for i, dep1 in enumerate(deputados):
        for j, dep2 in enumerate(deputados):
            if i == j:
                correlacao[i, j] = 1
            else:
                if graph.has_edge(dep1, dep2):
                    correlacao[i, j] = graph[dep1][dep2]['weight']
    
    # Concatena o nome do deputado com o seu respectivo partido e coloca em ordem alfabética
    for i in range(len(deputados)):
            deputados[i] = (deputados[i], graph.nodes[deputados[i]]['party'])
    deputados = sorted(deputados, key=lambda x: x[1])
    for i in range(len(deputados)):
            deputados[i] = deputados[i][0] + ' (' + deputados[i][1] + ')'

    # Plotar o heatmap
    figure = Canvas(plt.figure())
    plt.title('Correlação entre Deputados')
    plt.imshow(correlacao, cmap='CMRmap', interpolation='none', aspect='auto')
    plt.xticks(range(len(deputados)), deputados, rotation=45, ha="right", fontsize=6)
    plt.yticks(range(len(deputados)), deputados, fontsize=6)
    plt.colorbar(label='Nível de Correlação')
    plt.tight_layout()
    figure.draw()
    return figure
