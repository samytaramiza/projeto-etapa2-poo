
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QComboBox, QTableWidget,
    QTableWidgetItem, QMessageBox
)

from modelo.unidades import Matriz, Filial


class AbaUnidades(QWidget):
    def __init__(self, rede):
        super().__init__()

        self.rede = rede

        layout = QVBoxLayout(self)

        titulo = QLabel("Cadastro de Unidades")
        titulo.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(titulo)

        self.tipo = QComboBox()
        self.tipo.addItems(["Matriz", "Filial"])

        self.nome = QLineEdit()
        self.nome.setPlaceholderText("Nome da unidade")

        self.endereco = QLineEdit()
        self.endereco.setPlaceholderText("Endereço")

        self.matriz = QComboBox()

        layout.addWidget(QLabel("Tipo de unidade:"))
        layout.addWidget(self.tipo)

        layout.addWidget(QLabel("Nome:"))
        layout.addWidget(self.nome)

        layout.addWidget(QLabel("Endereço:"))
        layout.addWidget(self.endereco)

        layout.addWidget(QLabel("Matriz responsável (para filial):"))
        layout.addWidget(self.matriz)

        botoes = QHBoxLayout()

        btn_cadastrar = QPushButton("Cadastrar")
        btn_cadastrar.clicked.connect(self.cadastrar_unidade)

        btn_excluir = QPushButton("Excluir selecionada")
        btn_excluir.clicked.connect(self.excluir_unidade)

        botoes.addWidget(btn_cadastrar)
        botoes.addWidget(btn_excluir)

        layout.addLayout(botoes)

        self.tabela = QTableWidget()
        self.tabela.setColumnCount(3)
        self.tabela.setHorizontalHeaderLabels(
            ["Nome", "Endereço", "Tipo"]
        )

        layout.addWidget(self.tabela)

        self.tipo.currentTextChanged.connect(self.atualizar_campos)

        self.atualizar_tabela()
        self.atualizar_matrizes()
        self.atualizar_campos()

    def atualizar_campos(self):
        eh_filial = self.tipo.currentText() == "Filial"
        self.matriz.setEnabled(eh_filial)

    def atualizar_matrizes(self):
        self.matriz.clear()

        for unidade in self.rede.unidades:
            if isinstance(unidade, Matriz):
                self.matriz.addItem(unidade.nome, unidade)

    def atualizar_tabela(self):
        unidades = self.rede.unidades
        self.tabela.setRowCount(len(unidades))

        for linha, unidade in enumerate(unidades):
            self.tabela.setItem(
                linha, 0, QTableWidgetItem(unidade.nome)
            )
            self.tabela.setItem(
                linha, 1, QTableWidgetItem(unidade.endereco)
            )
            self.tabela.setItem(
                linha, 2, QTableWidgetItem(unidade.tipo)
            )

    def cadastrar_unidade(self):
        nome = self.nome.text().strip()
        endereco = self.endereco.text().strip()

        if not nome or not endereco:
            QMessageBox.warning(
                self, "Atenção", "Preencha todos os campos."
            )
            return

        try:
            if self.tipo.currentText() == "Matriz":
                unidade = Matriz(nome, endereco)

            else:
                matriz = self.matriz.currentData()

                if matriz is None:
                    QMessageBox.warning(
                        self, "Atenção",
                        "Cadastre ou selecione uma matriz."
                    )
                    return

                unidade = Filial(nome, endereco, matriz)

            if not hasattr(self.rede, "adicionar_unidade"):
                if isinstance(unidade, Filial):
                    unidade.matriz.remover_filial(unidade)

                QMessageBox.information(
                    self, "Integração pendente",
                    "O cadastro depende do método "
                    "adicionar_unidade() no arquivo rede.py."
                )
                return

            self.rede.adicionar_unidade(unidade)

            self.nome.clear()
            self.endereco.clear()

            self.atualizar_tabela()
            self.atualizar_matrizes()

            QMessageBox.information(
                self, "Sucesso", "Unidade cadastrada."
            )

        except Exception as erro:
            QMessageBox.warning(self, "Erro", str(erro))

    def excluir_unidade(self):
        linha = self.tabela.currentRow()

        if linha < 0:
            QMessageBox.warning(
                self, "Atenção",
                "Selecione uma unidade para excluir."
            )
            return

        unidade = self.rede.unidades[linha]

        if not hasattr(self.rede, "remover_unidade"):
            QMessageBox.information(
                self, "Integração pendente",
                "A exclusão depende do método "
                "remover_unidade() no arquivo rede.py."
            )
            return

        try:
            if not unidade.pode_ser_excluida():
                QMessageBox.warning(
                    self, "Atenção",
                    "Esta unidade não pode ser excluída."
                )
                return

            self.rede.remover_unidade(unidade)

            if isinstance(unidade, Filial):
                unidade.matriz.remover_filial(unidade)

            self.atualizar_tabela()
            self.atualizar_matrizes()

            QMessageBox.information(
                self, "Sucesso", "Unidade excluída."
            )

        except Exception as erro:
            QMessageBox.warning(self, "Erro", str(erro))
