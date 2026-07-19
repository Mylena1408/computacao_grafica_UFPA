class DDA:
    """
    Algoritmo DDA (Digital Differential Analyzer)
    """

    @staticmethod
    def calcular(x1, y1, x2, y2):

        pontos = []

        dx = x2 - x1
        dy = y2 - y1

        passos = max(abs(dx), abs(dy))

        # Caso especial: um único ponto
        if passos == 0:
            return [(x1, y1)]

        incremento_x = dx / passos
        incremento_y = dy / passos

        x = x1
        y = y1

        for _ in range(passos + 1):

            pontos.append((round(x), round(y)))

            x += incremento_x
            y += incremento_y
            

        return pontos