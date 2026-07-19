class Bresenham:
    """
    Implementação completa do algoritmo de Bresenham
    para todos os octantes.
    """

    @staticmethod
    def calcular(x1, y1, x2, y2):

        pontos = []

        dx = abs(x2 - x1)
        dy = abs(y2 - y1)

        # Sentido da reta
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1

        # Caso 1: reta mais horizontal
        if dx >= dy:

            erro = dx // 2

            while x1 != x2:

                pontos.append((x1, y1))

                erro -= dy

                if erro < 0:
                    y1 += sy
                    erro += dx

                x1 += sx

        # Caso 2: reta mais vertical
        else:

            erro = dy // 2

            while y1 != y2:

                pontos.append((x1, y1))

                erro -= dx

                if erro < 0:
                    x1 += sx
                    erro += dy

                y1 += sy

        # Adiciona o último ponto
        pontos.append((x2, y2))

        return pontos