from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit,
    QComboBox,
    QGroupBox,
    QRadioButton
)


class Painel(QWidget):

    def __init__(self):

        super().__init__()

        self.setFixedWidth(280)

        layout_principal = QVBoxLayout()

        # ==========================================
        # Algoritmos
        # ==========================================

        grupo_algoritmo = QGroupBox("Algoritmo")

        layout_algoritmo = QVBoxLayout()

        self.combo_algoritmo = QComboBox()
        self.combo_algoritmo.addItems([
            "Bresenham",
            "DDA",
            "Circunferência",
            "Elipse",
            "Bezier",
            "Polilinha",
            "Projeção Orto.",
            "Projeção Obliqua.",
            "Projeção Perspectiva.",
        ])

        layout_algoritmo.addWidget(self.combo_algoritmo)

        grupo_algoritmo.setLayout(layout_algoritmo)
        # ==========================================
        # Entrada
        # ==========================================

        grupo_entrada = QGroupBox("Modo de Entrada")

        layout_entrada = QVBoxLayout()

        self.radio_mouse = QRadioButton("Clique no Canvas")
        self.radio_manual = QRadioButton("Digitar Coordenadas")

        self.radio_mouse.setChecked(True)

        layout_entrada.addWidget(self.radio_mouse)
        layout_entrada.addWidget(self.radio_manual)

        grupo_entrada.setLayout(layout_entrada)

        # ==========================================
        # Coordenadas
        # ==========================================

        grupo_coord = QGroupBox("Coordenadas")

        layout_coord = QVBoxLayout()

        self.x1 = QLineEdit()
        self.y1 = QLineEdit()
        self.x2 = QLineEdit()
        self.y2 = QLineEdit()

        self.x1.setPlaceholderText("X1")
        self.y1.setPlaceholderText("Y1")
        self.x2.setPlaceholderText("X2")
        self.y2.setPlaceholderText("Y2")

        layout_coord.addWidget(self.x1)
        layout_coord.addWidget(self.y1)
        layout_coord.addWidget(self.x2)
        layout_coord.addWidget(self.y2)

        grupo_coord.setLayout(layout_coord)

        # ==========================================
        # Bezier
        # ==========================================

        self.grupo_bezier = QGroupBox("Grau da Curva")

        layout_bezier = QVBoxLayout()

        self.combo_bezier = QComboBox()
        self.combo_bezier.addItems([
            "Grau 2",
            "Grau 3"
        ])

        layout_bezier.addWidget(QLabel("Pontos de controle:"))
        layout_bezier.addWidget(self.combo_bezier)

        self.grupo_bezier.setLayout(layout_bezier)

        # ==========================================
        # Botões
        # ==========================================

        self.botao_desenhar = QPushButton("Desenhar")

        self.botao_limpar = QPushButton("Limpar Canvas")

        # ==========================================

        layout_principal.addWidget(grupo_algoritmo)
        
        layout_principal.addWidget(self.grupo_bezier)

        layout_principal.addWidget(grupo_entrada)

        layout_principal.addWidget(grupo_coord)

        layout_principal.addWidget(self.botao_desenhar)

        layout_principal.addWidget(self.botao_limpar)

        layout_principal.addStretch()
                # Inicialmente, o modo Mouse fica selecionado.
        self.alterar_modo_entrada()

        # Sempre que trocar o modo, atualiza os campos.
        self.radio_mouse.toggled.connect(
            self.alterar_modo_entrada
        )

        self.radio_manual.toggled.connect(
            self.alterar_modo_entrada
        )
        self.grupo_bezier.hide()
        
        self.combo_algoritmo.currentTextChanged.connect(
        self.atualizar_interface
            )
        self.setLayout(layout_principal)
        
    # ==================================================
    # Habilita/Desabilita os campos
    # ==================================================

    def alterar_modo_entrada(self):

        manual = self.radio_manual.isChecked()

        self.x1.setEnabled(manual)
        self.y1.setEnabled(manual)
        self.x2.setEnabled(manual)
        self.y2.setEnabled(manual)

        self.botao_desenhar.setEnabled(manual)

    def atualizar_interface(self):
        algoritmo = self.combo_algoritmo.currentText()
        if algoritmo == "Bezier":
            self.grupo_bezier.show()
        else:
            self.grupo_bezier.hide()
            
    def grau_bezier(self):

        if self.combo_bezier.currentText() == "Grau 2":
            return 2

        return 3