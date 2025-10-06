#!/bin/python3
#
#   main.py:
#
#   O código presente tem como finalidade executar a aplicação como um todo,
#   construira interface gráfica do usuário e realizar a aquisição de dados
#   a partir da mesma, além de realizar a exibição dos resultados.
#

import sys
import data_processor
import data_plotter
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout
from matplotlib.backends.backend_qt5agg import NavigationToolbar2QT as NavigationToolbar
from user_interface import Ui_MainWindow

#Constroi a interface gráfica do usuário, realiza a aquisisão de dados
#a partir da mesma e realiza a exibição dos resultados:
class MainWindow(QWidget):

    #Constrói e inicializa a interface gráfica:
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.generate)
    
    #Realiza a leitura das informações necessárias e retorna o grafo:
    def input(self):
        year = self.ui.comboBox.currentText()
        parties = self.ui.lineEdit.text().upper().split()
        threshold = self.ui.horizontalSlider.value() / 100
        return data_processor.process(year, parties, threshold)
    
    #Recebe o grafo, realiza a plotagem e exibe o resultado na interface do usuário:
    def output(self, graph):
        self.ui.progressBar.setValue(0)
        graph_figure = data_plotter.plot_graph(graph[1])
        self.ui.progressBar.setValue(25)
        heatmap_figure = data_plotter.plot_heatmap(graph[0])
        self.ui.progressBar.setValue(50)
        centrality_figure = data_plotter.plot_centrality(graph[2])
        self.ui.progressBar.setValue(75)
        tab0 = QWidget()
        layout0 = QVBoxLayout(tab0)
        toolbar0 = NavigationToolbar(graph_figure, tab0)
        layout0.addWidget(graph_figure)
        layout0.addWidget(toolbar0)
        self.ui.tabWidget.removeTab(0)
        self.ui.tabWidget.insertTab(0, tab0, "Grafo")
        tab1 = QWidget()
        layout1 = QVBoxLayout(tab1)
        toolbar1 = NavigationToolbar(heatmap_figure, tab1)
        layout1.addWidget(heatmap_figure)
        layout1.addWidget(toolbar1)
        self.ui.tabWidget.removeTab(1)
        self.ui.tabWidget.insertTab(1, tab1, "Correlação")
        tab2 = QWidget()
        layout2 = QVBoxLayout(tab2)
        toolbar2 = NavigationToolbar(centrality_figure, tab2)
        layout2.addWidget(centrality_figure)
        layout2.addWidget(toolbar2)
        self.ui.tabWidget.removeTab(2)
        self.ui.tabWidget.insertTab(2, tab2, "Centralidade")
        self.ui.tabWidget.setCurrentIndex(0)
        self.ui.progressBar.setValue(100)
    
    #Executa a entrada e a saída de dados da interface do usuário:
    def generate(self):
        self.output(self.input())

#Executa a aplicação como um todo:
if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = MainWindow()
    widget.show()
    sys.exit(app.exec())
