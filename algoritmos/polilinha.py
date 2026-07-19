class Polilinha:

    @staticmethod
    def calcular(pontos, algoritmo_reta):

        resultado = []

        for i in range(len(pontos) - 1):

            p1 = pontos[i]
            p2 = pontos[i + 1]

            segmento = algoritmo_reta.calcular(
                p1[0], p1[1],
                p2[0], p2[1]
            )

            resultado.extend(segmento)

        return resultado