
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QComboBox,
    QSpinBox, QPushButton, QMessageBox
)

from modelo.excecoes import EstoqueError


class AbaTransferencia(QWidget):

    def __init__(self, rede):
        super().__init__()
        self.rede = rede

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Transferência de Estoque"))

        self.origem = QComboBox()
        self.destino = QComboBox()
        self.produto = QComboBox()

        self.quantidade = QSpinBox()
        self.quantidade.setRange(1, 1000000)

        layout.addWidget(QLabel("Origem:"))
        layout.addWidget(self.origem)
        layout.addWidget(QLabel("Destino:"))
        layout.addWidget(self.destino)
        layout.addWidget(QLabel("Produto:"))
        layout.addWidget(self.produto)
        layout.addWidget(QLabel("Quantidade:"))
        layout.addWidget(self.quantidade)

        atualizar = QPushButton("Atualizar listas")
        atualizar.clicked.connect(self.atualizar_listas)
        layout.addWidget(atualizar)

        transferir = QPushButton("Realizar transferência")
        transferir.clicked.connect(self.realizar_transferencia)
        layout.addWidget(transferir)

        self.atualizar_listas()

    def atualizar_listas(self):
        self.origem.clear()
        self.destino.clear()
        self.produto.clear()

        for unidade in self.rede.unidades:
            self.origem.addItem(unidade.nome, unidade)
            self.destino.addItem(unidade.nome, unidade)

        for produto in self.rede.produtos:
            self.produto.addItem(produto.nome, produto)

    def realizar_transferencia(self):
        origem = self.origem.currentData()
        destino = self.destino.currentData()
        produto = self.produto.currentData()

        if origem is None or destino is None or produto is None:
            QMessageBox.warning(
                self,
                "Atenção",
                "Selecione origem, destino e produto."
            )
            return

        if origem == destino:
            QMessageBox.warning(
                self,
                "Atenção",
                "A unidade de origem e destino devem ser diferentes."
        )
            return
        try:
            self.rede.transferir(
                origem,
                destino,
                produto,
                self.quantidade.value()
            )
            QMessageBox.information(
                self,
                "Sucesso",
                "Transferência realizada com sucesso."
            )
        except EstoqueError as erro:
            QMessageBox.warning(
                self,
                "Erro", str(erro))
