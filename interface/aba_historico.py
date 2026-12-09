
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QTableWidget, QTableWidgetItem
)


class AbaHistorico(QWidget):
    def __init__(self, rede):
        super().__init__()

        self.rede = rede

        layout = QVBoxLayout(self)

        titulo = QLabel("Histórico de Transferências")
        titulo.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(titulo)

        self.tabela = QTableWidget()
        self.tabela.setColumnCount(5)

        self.tabela.setHorizontalHeaderLabels([
            "Produto",
            "Quantidade",
            "Origem",
            "Destino",
            "Data e hora"
        ])

        self.tabela.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
)

        layout.addWidget(self.tabela)

        self.atualizar_historico()

    def atualizar_historico(self):
        historico = self.rede.historico

        self.tabela.setRowCount(len(historico))

        for linha, transferencia in enumerate(historico):
            self.tabela.setItem(
                linha, 0,
                QTableWidgetItem(transferencia.produto.nome)
            )

            self.tabela.setItem(
                linha, 1,
                QTableWidgetItem(str(transferencia.quantidade))
            )

            self.tabela.setItem(
                linha, 2,
                QTableWidgetItem(transferencia.origem.nome)
            )

            self.tabela.setItem(
                linha, 3,
                QTableWidgetItem(transferencia.destino.nome)
            )

            self.tabela.setItem(
                linha, 4,
                QTableWidgetItem(
                    transferencia.data_hora.strftime(
                        "%d/%m/%Y %H:%M"
                    )
                )
            )
