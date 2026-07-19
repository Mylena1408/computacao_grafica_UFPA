class Circunferencia:

    @staticmethod
    def calcular(xc, yc, raio):

        pontos = []

        x = 0
        y = raio

        d = 1 - raio

        while x <= y:

            pontos.extend([

                ( xc + x, yc + y ),
                ( xc - x, yc + y ),
                ( xc + x, yc - y ),
                ( xc - x, yc - y ),

                ( xc + y, yc + x ),
                ( xc - y, yc + x ),
                ( xc + y, yc - x ),
                ( xc - y, yc - x )

            ])

            if d < 0:
                d += 2*x + 3

            else:
                d += 2*(x-y) + 5
                y -= 1

            x += 1

        return pontos