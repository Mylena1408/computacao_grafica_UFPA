
class SistemaCoordenadas:

    def __init__(self, largura, altura):

        self.largura = largura
        self.altura = altura

        self.limite = 11

    @property
    def tamanho_celula(self):

        return min(self.largura, self.altura) // (self.limite * 2 + 1)

    def mundo_para_tela(self, x, y):

        centro_x = self.largura // 2
        centro_y = self.altura // 2

        px = centro_x + x * self.tamanho_celula

        py = centro_y - y * self.tamanho_celula

        return px, py

    def tela_para_mundo(self, px, py):
        """
        Converte pixels da tela para coordenadas matemáticas.
        """

        centro_x = self.largura // 2
        centro_y = self.altura // 2

        x = round((px - centro_x) / self.tamanho_celula)
        y = round((centro_y - py) / self.tamanho_celula)

        return x, y