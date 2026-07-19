import sys

from PySide6.QtWidgets import QApplication

from interface.janela import JanelaPrincipal
from algoritmos.bresenham import Bresenham

def main():
    #pontos = Bresenham.calcular(2, 3, 8, 6)


    #for ponto in pontos:
    #    print(ponto)

    app = QApplication(sys.argv)

    janela = JanelaPrincipal()
    janela.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()