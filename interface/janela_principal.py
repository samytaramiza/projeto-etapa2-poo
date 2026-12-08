from PySide6.QtWidgets import (
    QMainWindow,
    QTabWidget,
    QWidget,
    QVBoxLayout,
    QLabel
)

from interface.aba_produtos import AbaProdutos


class AbaPlaceholder(QWidget):
    """Exibe uma mensagem enquanto a aba ainda está em desenvolvimento."""

    def __init__(self, nome_aba):
        super().__init__()

        layout = QVBoxLayout(self)

        mensagem = QLabel(
            f"A aba {nome_aba} ainda está em desenvolvimento."
        )

        mensagem.setStyleSheet(
            "font-size: 16px; padding: 20px;"
        )

        layout.addWidget(mensagem)

class JanelaPrincipal(QMainWindow):
    def __init__(self, rede):
        super().__init__()

        self.rede = rede

        self.setWindowTitle("Sistema de Gerenciamento de Estoque")
        self.resize(1000, 650)

        self.abas = QTabWidget()

        self.setCentralWidget(self.abas)

        self.criar_abas()

    def criar_abas(self):

        self.abas.addTab(
            AbaPlaceholder("Unidades"),
            "Unidades"
        )

        self.abas.addTab(
            AbaProdutos(),
            "Produtos"
        )

        self.abas.addTab(
            AbaPlaceholder("Entrada"),
            "Entrada"
        )

        self.abas.addTab(
            AbaPlaceholder("Transferência"),
            "Transferência"
        )

        self.abas.addTab(
            AbaPlaceholder("Consulta"),
            "Consulta"
        )

        self.abas.addTab(
            AbaPlaceholder("Histórico"),
            "Histórico"
        )
