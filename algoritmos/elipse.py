class Elipse:

    @staticmethod
    def calcular(xc, yc, rx, ry):

        pontos = []

        x = 0
        y = ry

        rx2 = rx * rx
        ry2 = ry * ry

        dx = 0
        dy = 2 * rx2 * y
        d1 = ry2 - (rx2 * ry) + (0.25 * rx2)

        print("=== ELIPSE ===")
        print(f"Centro: ({xc}, {yc})")
        print(f"rx = {rx}")
        print(f"ry = {ry}")
    
        while dx < dy:
            pontos.extend([

                (xc + x, yc + y),
                (xc - x, yc + y),
                (xc + x, yc - y),
                (xc - x, yc - y)

            ])

            if d1 < 0:
                x += 1
                dx += 2 * ry2
                d1 += dx + ry2
            else:
                x += 1
                y -= 1
                dx += 2 * ry2
                dy -= 2 * rx2
                d1 += dx - dy + ry2

        # Region 2
        d2 = (ry2) * ((x + 0.5) * (x + 0.5)) + (rx2) * ((y - 1) * (y - 1)) - (rx2 * ry2)
        while y >= 0:
            pontos.extend([
                (xc + x, yc + y),
                (xc - x, yc + y),
                (xc + x, yc - y),
                (xc - x, yc - y)
            ])

            if d2 > 0:
                y -= 1
                dy -= 2 * rx2
                d2 += rx2 - dy
            else:
                y -= 1
                x += 1
                dx += 2 * ry2
                dy -= 2 * rx2
                d2 += dx - dy + rx2

        return pontos