from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QComboBox,
    QSpinBox, QPushButton, QMessageBox
)

from modelo.excecoes import EstoqueError


class AbaEntrada(QWidget):

    def __init__(self, rede):
        super().__init__()
        self.rede = rede

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Entrada de Estoque"))

        self.unidade = QComboBox()
        self.produto = QComboBox()
        self.quantidade = QSpinBox()
        self.quantidade.setRange(1, 1000000)

        layout.addWidget(QLabel("Unidade:"))
        layout.addWidget(self.unidade)
        layout.addWidget(QLabel("Produto:"))
        layout.addWidget(self.produto)
        layout.addWidget(QLabel("Quantidade:"))
        layout.addWidget(self.quantidade)

        atualizar = QPushButton("Atualizar listas")
        atualizar.clicked.connect(self.atualizar_listas)
        layout.addWidget(atualizar)

        registrar = QPushButton("Registrar entrada")
        registrar.clicked.connect(self.registrar)
        layout.addWidget(registrar)

        self.atualizar_listas()

    def atualizar_listas(self):
        self.unidade.clear()
        self.produto.clear()

        for unidade in self.rede.unidades:
            self.unidade.addItem(unidade.nome, unidade)

        for produto in self.rede.produtos:
            self.produto.addItem(produto.nome, produto)

    def registrar(self):
        unidade = self.unidade.currentData()
        produto = self.produto.currentData()

        if unidade is None or produto is None:
            QMessageBox.warning(
                self, "Atenção", "Selecione unidade e produto."
            )
            return

        try:
            self.rede.registrar_entrada(
                unidade, produto, self.quantidade.value()
            )
            QMessageBox.information(
                self, "Sucesso", "Entrada registrada."
            )
        except EstoqueError as erro:
            QMessageBox.warning(self, "Erro", str(erro))
