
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

from interface.aba_entrada import AbaEntrada
from interface.aba_transferencia import AbaTransferencia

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
        self.aba_produtos = AbaProdutos(self.rede)
        self.aba_consulta = AbaConsulta(self.rede)
        self.aba_historico = AbaHistorico(self.rede)

        # Abas responsáveis pela movimentação do estoque.
        self.aba_entrada = AbaEntrada(self.rede)
        self.aba_transferencia = AbaTransferencia(self.rede)

        self.abas.addTab(self.aba_unidades, "Unidades")
        self.abas.addTab(self.aba_produtos, "Produtos")
        self.abas.addTab(self.aba_entrada, "Entrada")
        self.abas.addTab(self.aba_transferencia, "Transferência")
        self.abas.addTab(self.aba_consulta, "Consulta")
        self.abas.addTab(self.aba_historico, "Histórico")
        self.abas.currentChanged.connect(self.atualizar_listas)

    def atualizar_listas(self, indice):
        self.aba_entrada.atualizar_listas()
        self.aba_transferencia.atualizar_listas()
        self.aba_consulta.atualizar_unidades()
        self.aba_historico.atualizar_historico()