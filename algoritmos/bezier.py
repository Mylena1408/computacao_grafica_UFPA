class Bezier:

    @staticmethod
    def calcular(pontos_controle):

        pontos = []

        grau = len(pontos_controle)

        if grau not in [3, 4]:
            return pontos

        t = 0.0

        while t <= 1.0:

            # ===========================
            # Bézier Grau 2
            # ===========================
            if grau == 3:

                p0, p1, p2 = pontos_controle

                x = (
                    (1 - t) ** 2 * p0[0]
                    + 2 * (1 - t) * t * p1[0]
                    + t ** 2 * p2[0]
                )

                y = (
                    (1 - t) ** 2 * p0[1]
                    + 2 * (1 - t) * t * p1[1]
                    + t ** 2 * p2[1]
                )

            # ===========================
            # Bézier Grau 3
            # ===========================
            else:

                p0, p1, p2, p3 = pontos_controle

                x = (
                    (1 - t) ** 3 * p0[0]
                    + 3 * (1 - t) ** 2 * t * p1[0]
                    + 3 * (1 - t) * t ** 2 * p2[0]
                    + t ** 3 * p3[0]
                )

                y = (
                    (1 - t) ** 3 * p0[1]
                    + 3 * (1 - t) ** 2 * t * p1[1]
                    + 3 * (1 - t) * t ** 2 * p2[1]
                    + t ** 3 * p3[1]
                )

            pontos.append(
                (
                    round(x),
                    round(y)
                )
            )

            t += 0.01

        return pontos