import math


class Projecoes:

    @staticmethod
    def ortogonal(vertices):
        
        """
        Projeção ortogonal no plano XY.
        Descarta a coordenada Z.
        """

        vertices2d = []

        for x, y, z in vertices:
            vertices2d.append((x, y))

        return vertices2d


    @staticmethod
    def obliqua(vertices):

        angulo = math.radians(45)
        fator = 0.5

        vertices2d = []

        for x, y, z in vertices:
            x2 = x + fator * z * math.cos(angulo)
            y2 = y + fator * z * math.sin(angulo)

            vertices2d.append((
                round(x2),
                round(y2)
            ))

        return vertices2d
    @staticmethod
    @staticmethod
    def perspectiva(vertices, d=5):

        print(">>> ENTROU NA FUNÇÃO PERSPECTIVA")
        print("Vértices recebidos:")
        print(vertices)

        vertices2d = []

        for x, y, z in vertices:
            fator = d / (d + z)
            xp = x * fator
            yp = y * fator
            vertices2d.append(
            (xp, yp)
        )

        return vertices2d