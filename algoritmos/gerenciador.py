from algoritmos.bresenham import Bresenham
from algoritmos.dda import DDA
from algoritmos.circunferencia import Circunferencia
from algoritmos.elipse import Elipse
from algoritmos.bezier import Bezier
from algoritmos.polilinha import Polilinha
from algoritmos.projecoes import Projecoes


class GerenciadorAlgoritmos:
    """
    Responsável por fornecer o algoritmo
    selecionado pelo usuário.
    """

    algoritmos = {
        "Bresenham": Bresenham,
        "DDA": DDA,
        "Circunferência": Circunferencia,
        "Elipse": Elipse,
        "Bezier": Bezier,
        "Polilinha": Polilinha,
        "Projeção Orto.": Projecoes,
        "Projeção Obliqua.": Projecoes,
    }

    @classmethod
    def obter(cls, nome):
        algoritmo = cls.algoritmos.get(nome)

        print(f"[GERENCIADOR] Nome solicitado: {nome}")
        print(f"[GERENCIADOR] Classe retornada: {algoritmo}")

        return algoritmo