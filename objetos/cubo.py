class Cubo:

    def __init__(self):

        self.vertices = [

            (0, 0, 0),
            (4, 0, 0),
            (4, 4, 0),
            (0, 4, 0),

            (0, 0, 4),
            (4, 0, 4),
            (4, 4, 4),
            (0, 4, 4)

        ]

        self.arestas = [

            # Face frontal
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 0),

            # Face traseira
            (4, 5),
            (5, 6),
            (6, 7),
            (7, 4),

            # Ligações
            (0, 4),
            (1, 5),
            (2, 6),
            (3, 7)

        ]