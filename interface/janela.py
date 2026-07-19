from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout
)

from interface.canvas import Canvas
from interface.painel import Painel


class JanelaPrincipal(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("Computação Gráfica - UFPA - Mylena dos Reis Sobral 202211140016")

        self.resize(1200, 800)

        central = QWidget()

        self.setCentralWidget(central)

        layout = QHBoxLayout()

        self.canvas = Canvas()

        self.painel = Painel()
        self.painel.botao_limpar.clicked.connect(
            self.canvas.limpar_canvas)
        
        self.painel.botao_desenhar.clicked.connect(
            self.desenhar_manual)
        
        self.painel.combo_algoritmo.currentTextChanged.connect(
            self.canvas.definir_algoritmo)
        
        self.painel.combo_bezier.currentIndexChanged.connect(
            self.atualizar_grau_bezier)
        
        layout.addWidget(self.canvas, 4)

        layout.addWidget(self.painel, 1)

        central.setLayout(layout)
        
    # ==================================================
    # Desenho por coordenadas digitadas
    # ==================================================

    def desenhar_manual(self):

        try:

            x1 = int(self.painel.x1.text())
            y1 = int(self.painel.y1.text())
            x2 = int(self.painel.x2.text())
            y2 = int(self.painel.y2.text())

            self.canvas.definir_pontos(
                x1,
                y1,
                x2,
                y2
            )

        except ValueError:

            print("Digite apenas números inteiros.")
    def algoritmo_selecionado(self):
        return self.painel.combo_algoritmo.currentText()
    def grau_bezier(self):
        return self.painel.grau_bezier()
    def atualizar_grau_bezier(self):

        grau = self.painel.grau_bezier()
        self.canvas.definir_grau_bezier(grau)