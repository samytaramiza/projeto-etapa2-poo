
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QComboBox,
    QPushButton, QTableWidget, QTableWidgetItem,
    QMessageBox
)


class AbaConsulta(QWidget):
    def __init__(self, rede):
        super().__init__()

        self.rede = rede

        layout = QVBoxLayout(self)

        titulo = QLabel("Consulta de Estoque")
        titulo.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(titulo)

        self.unidade = QComboBox()
        layout.addWidget(QLabel("Selecione a unidade:"))
        layout.addWidget(self.unidade)

        self.btn_consultar = QPushButton("Consultar estoque")
        self.btn_consultar.clicked.connect(self.consultar)
        layout.addWidget(self.btn_consultar)

        self.tabela = QTableWidget()
        self.tabela.setColumnCount(3)
        self.tabela.setHorizontalHeaderLabels(
            ["Código", "Produto", "Quantidade"]
        )
        self.tabela.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
)
        layout.addWidget(self.tabela)

        self.atualizar_unidades()

    def atualizar_unidades(self):
        self.unidade.clear()

        for unidade in self.rede.unidades:
            self.unidade.addItem(unidade.nome, unidade)

        self.tabela.setRowCount(0)

    def consultar(self):
        unidade = self.unidade.currentData()

        if unidade is None:
            QMessageBox.warning(
                self, "Atenção", "Nenhuma unidade cadastrada."
            )
            return

        estoque = unidade.estoque_consolidado()

        self.tabela.setRowCount(len(estoque))

        for linha, (produto, item) in enumerate(estoque.items()):
            self.tabela.setItem(
                linha, 0,
                QTableWidgetItem(str(produto.codigo))
            )

            self.tabela.setItem(
                linha, 1,
                QTableWidgetItem(produto.nome)
            )

            self.tabela.setItem(
                linha, 2,
                QTableWidgetItem(str(item))
            )