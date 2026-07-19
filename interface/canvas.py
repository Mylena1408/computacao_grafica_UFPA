import math
from algoritmos.polilinha import Polilinha
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QColor, QPen
from PySide6.QtCore import Qt
from algoritmos.projecoes import Projecoes
from algoritmos.bresenham import Bresenham
from objetos.cubo import Cubo

from utils.coordenadas import SistemaCoordenadas
from algoritmos.gerenciador import GerenciadorAlgoritmos


class Canvas(QWidget):

    def __init__(self):
        super().__init__()
        self.cubo = Cubo()
        self.escala_projecao = 20
        self.grau_bezier = 3
        self.algoritmo_atual = "Bresenham"
        self.setMinimumSize(800, 800)

        # Pontos da reta
        self.ponto_inicial = None
        self.ponto_final = None
        # Pontos de controle da Bézier
        self.pontos_bezier = []
        self.pontos_polilinha = []
        

    def definir_grau_bezier(self, grau):
        self.grau_bezier = grau
        print(f"[CANVAS] Grau da Bézier: {grau}")

    def definir_algoritmo(self, nome):

        self.algoritmo_atual = nome

        print(f"[CANVAS] Algoritmo selecionado: {nome}")

        self.update()
    # ==================================================
    # Evento de Pintura
    # ==================================================

    def paintEvent(self, event):

        painter = QPainter(self)
        print(">>> ENTROU NO PAINT EVENT <<<")
        # Fundo branco
        painter.fillRect(self.rect(), Qt.white)

        # Sistema de coordenadas
        coord = SistemaCoordenadas(
            self.width(),
            self.height()
        )

        # Grade
        self.desenhar_grade(painter, coord)

        # Eixos X e Y
        self.desenhar_eixos(painter, coord)
        self.desenhar_pontos(painter, coord)

        # Linha usando o Qt (referência)
        # self.desenhar_linha_referencia(painter, coord)

        # Linha usando Bresenham
        self.desenhar_algoritmo(painter, coord)

    # ==================================================
    # Grade
    # ==================================================

    def mousePressEvent(self, event):

        coord = SistemaCoordenadas(
            self.width(),
            self.height()
        )

        x, y = coord.tela_para_mundo(
            event.position().x(),
            event.position().y()
        )

        if self.algoritmo_atual == "Projeção Ortográfica":
            return

        if self.algoritmo_atual == "Polilinha":
            self.pontos_polilinha.append((x, y))
            print(f"Ponto {len(self.pontos_polilinha)}: {(x, y)}")
            self.update()
            return

        if self.algoritmo_atual == "Bezier":
            grau = self.grau_bezier
            limite = 3 if grau == 2 else 4

            if len(self.pontos_bezier) < limite:
                self.pontos_bezier.append((x, y))
                print(f"Ponto {len(self.pontos_bezier)}: {(x, y)}")

            self.update()
            return

        if self.ponto_inicial is None:
            self.ponto_inicial = (x, y)
            print(f"Primeiro ponto: {self.ponto_inicial}")

        elif self.ponto_final is None:
            self.ponto_final = (x, y)
            print(f"Segundo ponto: {self.ponto_final}")

        else:
            self.ponto_inicial = (x, y)
            self.ponto_final = None
            print("Nova reta iniciada.")
            print(f"Primeiro ponto: {self.ponto_inicial}")

        self.update()
    # Cria o cubo UMA ÚNICA VEZ
        self.cubo = Cubo()

    def desenhar_grade(self, painter, coord):

        painter.setPen(QPen(QColor(220, 220, 220)))

        # Linhas verticais
        for x in range(-11, 12):

            x1, y1 = coord.mundo_para_tela(x, -11)
            x2, y2 = coord.mundo_para_tela(x, 11)

            painter.drawLine(x1, y1, x2, y2)

        # Linhas horizontais
        for y in range(-11, 12):

            x1, y1 = coord.mundo_para_tela(-11, y)
            x2, y2 = coord.mundo_para_tela(11, y)

            painter.drawLine(x1, y1, x2, y2)

    # ==================================================
    # Eixos cartesianos
    # ==================================================

    def desenhar_eixos(self, painter, coord):

        painter.setPen(QPen(Qt.black, 2))

        # Eixo X

        x1, y1 = coord.mundo_para_tela(-11, 0)
        x2, y2 = coord.mundo_para_tela(11, 0)

        painter.drawLine(x1, y1, x2, y2)

        # Eixo Y

        x1, y1 = coord.mundo_para_tela(0, -11)
        x2, y2 = coord.mundo_para_tela(0, 11)

        painter.drawLine(x1, y1, x2, y2)
        
    # ==================================================
    # Clique do Mouse
    # ==================================================

    
        
    # ==================================================
    # Desenha os pontos selecionados
    # ==================================================

    def desenhar_pontos(self, painter, coord):

        painter.setBrush(Qt.red)
        painter.setPen(Qt.red)

        if self.ponto_inicial is not None:

            px, py = coord.mundo_para_tela(
                self.ponto_inicial[0],
                self.ponto_inicial[1]
            )

            painter.drawEllipse(px - 4, py - 4, 8, 8)

        if self.ponto_final is not None:

            px, py = coord.mundo_para_tela(
                self.ponto_final[0],
                self.ponto_final[1]
            )

            painter.drawEllipse(px - 4, py - 4, 8, 8)
        # ==========================================
        # Pontos de controle da Bézier
        # ==========================================

        if self.algoritmo_atual == "Bezier":
            painter.setBrush(Qt.red)
            painter.setPen(Qt.red)

            for ponto in self.pontos_bezier:
                px, py = coord.mundo_para_tela(
                    ponto[0],
                    ponto[1]
                )

                painter.drawEllipse(
                    px - 4,
                    py - 4,
                    8,
                    8
                )
        
    # ==================================================
    # Linha de Referência (Qt)
    # ==================================================

    def desenhar_linha_referencia(self, painter, coord):

        if self.ponto_inicial is None:
            return

        if self.ponto_final is None:
            return

        painter.setPen(QPen(Qt.darkGreen, 2))

        x1, y1 = coord.mundo_para_tela(
            self.ponto_inicial[0],
            self.ponto_inicial[1]
        )

        x2, y2 = coord.mundo_para_tela(
            self.ponto_final[0],
            self.ponto_final[1]
        )

        painter.drawLine(x1, y1, x2, y2)
# ==================================================
# Desenha Retas (Bresenham e DDA)
# ==================================================

    def desenhar_reta(self, painter, coord):

        if self.ponto_inicial is None or self.ponto_final is None:
            return

        algoritmo = GerenciadorAlgoritmos.obter(
            self.algoritmo_atual
        )

        if algoritmo is None:
            return

        pontos = algoritmo.calcular(
            self.ponto_inicial[0],
            self.ponto_inicial[1],
            self.ponto_final[0],
            self.ponto_final[1]
        )

        painter.setBrush(Qt.blue)
        painter.setPen(Qt.blue)

        tamanho = 6

        for x, y in pontos:

            px, py = coord.mundo_para_tela(x, y)

            painter.drawRect(
                px - tamanho // 2,
                py - tamanho // 2,
                tamanho,
                tamanho
            )
    # ==================================================
    # Seleção de Algoritmo de Desenho
    # ==================================================

    def desenhar_algoritmo(self, painter, coord):
        print("ALGORITMO NO DESENHAR:")
        print(repr(self.algoritmo_atual))
        # Linha usa o algoritmo selecionado
        print(">>> ENTROU NO DESENHAR ALGORITMO <<<")
        if self.algoritmo_atual in ["Bresenham", "DDA"]:
            self.desenhar_reta(painter, coord)

        elif self.algoritmo_atual == "Circunferência":
            self.desenhar_circunferencia(painter, coord)

        elif self.algoritmo_atual == "Elipse":
            self.desenhar_elipse(painter, coord)
        elif self.algoritmo_atual == "Bezier":
            self.desenhar_bezier(painter, coord)
            
        elif self.algoritmo_atual == "Polilinha":
            self.desenhar_polilinha(painter, coord)
        elif self.algoritmo_atual in [
        "Projeção Orto.",
        "Projeção Obliqua.",
        "Projeção Perspectiva."
]:
            print("CHAMANDO DESENHAR PROJECAO")
            self.desenhar_projecao(painter, coord)
            
            

    # ==================================================
    # Desenha Circunferência
    # ==================================================

    def desenhar_circunferencia(self, painter, coord):

        if self.ponto_inicial is None or self.ponto_final is None:
            return

        

        xc, yc = self.ponto_inicial

        x2, y2 = self.ponto_final

        raio = round(
            math.sqrt(
                (x2 - xc) ** 2 +
                (y2 - yc) ** 2
            )
        )

        algoritmo = GerenciadorAlgoritmos.obter(
            "Circunferência"
        )

        if algoritmo is None:
            return

        pontos = algoritmo.calcular(
            xc,
            yc,
            raio
        )

        painter.setBrush(Qt.red)
        painter.setPen(Qt.red)

        tamanho = 6

        for x, y in pontos:

            px, py = coord.mundo_para_tela(x, y)

            painter.drawRect(
                px - tamanho // 2,
                py - tamanho // 2,
                tamanho,
                tamanho
            )
            

# ==================================================
# Desenha Elipse
# ==================================================
    def desenhar_elipse(self, painter, coord):

        if self.ponto_inicial is None or self.ponto_final is None:
            return

        xc, yc = self.ponto_inicial
        x2, y2 = self.ponto_final

        rx = abs(x2 - xc)
        ry = abs(y2 - yc)

        algoritmo = GerenciadorAlgoritmos.obter("Elipse")

        if algoritmo is None:
            return

        pontos = algoritmo.calcular(
            xc,
            yc,
            rx,
            ry
        )

        painter.setPen(Qt.darkMagenta)
        painter.setBrush(Qt.darkMagenta)

        tamanho = 6

        for x, y in pontos:

            px, py = coord.mundo_para_tela(x, y)

            painter.drawRect(
                px - tamanho // 2,
                py - tamanho // 2,
                tamanho,
                tamanho
            )
    def desenhar_bezier(self, painter, coord):

        algoritmo = GerenciadorAlgoritmos.obter("Bezier")

        if algoritmo is None:
            return

        if len(self.pontos_bezier) < 3:
            return

        pontos = algoritmo.calcular(
            self.pontos_bezier
        )

        painter.setPen(Qt.darkGreen)
        painter.setBrush(Qt.darkGreen)

        tamanho = 4

        for x, y in pontos:

            px, py = coord.mundo_para_tela(x, y)

            painter.drawRect(
                px - tamanho // 2,
                py - tamanho // 2,
                tamanho,
                tamanho
            )
# ==================================================
# Desenha Polilinha
# ==================================================

    def desenhar_polilinha(self, painter, coord):

        if len(self.pontos_polilinha) < 2:
            return

        algoritmo = GerenciadorAlgoritmos.obter("Bresenham")

        pontos = Polilinha.calcular(
            self.pontos_polilinha,
            algoritmo
        )

        painter.setBrush(Qt.blue)
        painter.setPen(Qt.blue)

        tamanho = 6

        for x, y in pontos:

            px, py = coord.mundo_para_tela(x, y)

            painter.drawRect(
                px - tamanho // 2,
                py - tamanho // 2,
                tamanho,
                tamanho
            )
            
# ==================================================
# Desenha Projeção Ortográfica
# ==================================================

    def desenhar_projecao(self, painter, coord):
        print(">>> ENTROU DESENHAR_PROJECAO <<<")

        if self.cubo is None:
            # sem cubo a projetar
            return
        print("VALOR EXATO DO ALGORITMO:")
        print(repr(self.algoritmo_atual))
        # Projeta os vértices do cubo para 2D
        if self.algoritmo_atual == "Projeção Orto.":
            vertices2d = Projecoes.ortogonal(self.cubo.vertices)
        elif self.algoritmo_atual == "Projeção Obliqua.":
            vertices2d = Projecoes.obliqua(self.cubo.vertices)
            
        elif self.algoritmo_atual == "Projeção Perspectiva.":

            print(">>> CANVAS ENTROU NA PERSPECTIVA <<<")
            print("ENTROU NO IF DA PERSPECTIVA")
            vertices2d = Projecoes.perspectiva(
                self.cubo.vertices,
                d=10
            )

            print("Resultado perspectiva:")
            print(vertices2d)
        else:
            return

        escala = 2
        vertices2d = [(x * escala, y * escala) for x, y in vertices2d]
        offset_x = 2
        offset_y = 2

        vertices2d = [
            (x + offset_x, y + offset_y)
            for x,y in vertices2d
        ]
        print("Vertices depois da escala:")
        print(vertices2d)

        painter.setPen(Qt.darkGreen)

        


            # Desenha cada pixel da aresta

        arestas = [
        (0,1),(1,2),(2,3),(3,0),
        (4,5),(5,6),(6,7),(7,4),
        (0,4),(1,5),(2,6),(3,7)
        ]

        for i, j in arestas:

            x1, y1 = vertices2d[i]
            x2, y2 = vertices2d[j]

            px1, py1 = coord.mundo_para_tela(x1, y1)
            px2, py2 = coord.mundo_para_tela(x2, y2)

            print("LINHA:")
            print((x1,y1), "->", (x2,y2))
            print("TELA:")
            print((px1,py1), "->", (px2,py2))

            painter.drawLine(
                px1,
                py1,
                px2,
                py2
            )

    # ==================================================
    # Limpa o Canvas
    # ==================================================

    def limpar_canvas(self):

        self.ponto_inicial = None
        self.ponto_final = None

        self.pontos_bezier = []
        self.pontos_polilinha = []

        self.cubo = None

        self.update()
        

    # ==================================================
    # Define os pontos manualmente
    # ==================================================

    def definir_pontos(self, x1, y1, x2, y2):

        self.ponto_inicial = (x1, y1)
        self.ponto_final = (x2, y2)

        self.update()