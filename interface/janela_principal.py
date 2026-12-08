
from PySide6.QtWidgets import (
    QMainWindow,
    QTabWidget,
    QWidget,
    QVBoxLayout,
    QLabel
)

from interface.aba_produtos import AbaProdutos
from interface.aba_unidades import AbaUnidades
from interface.aba_consulta import AbaConsulta
from interface.aba_historico import AbaHistorico


class AbaPlaceholder(QWidget):
    """Exibe uma mensagem enquanto a aba está em desenvolvimento."""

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

        self.setWindowTitle(
            "Sistema de Gerenciamento de Estoque"
        )

        self.resize(1000, 650)

        self.abas = QTabWidget()
        self.setCentralWidget(self.abas)

        self.criar_abas()

    def criar_abas(self):
        self.aba_unidades = AbaUnidades(self.rede)
        self.aba_consulta = AbaConsulta(self.rede)
        self.aba_historico = AbaHistorico(self.rede)

        self.abas.addTab(self.aba_unidades, "Unidades")
        self.abas.addTab(AbaProdutos(), "Produtos")
        self.abas.addTab(AbaPlaceholder("Entrada"), "Entrada")
        self.abas.addTab(
            AbaPlaceholder("Transferência"), "Transferência"
        )
        self.abas.addTab(self.aba_consulta, "Consulta")
        self.abas.addTab(self.aba_historico, "Histórico")
