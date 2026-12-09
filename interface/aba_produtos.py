
"""Aba de cadastro, edição e exclusão de produtos."""

from decimal import Decimal

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDoubleSpinBox,
    QFormLayout,
    QHeaderView,
    QHBoxLayout,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from modelo.produtos import Produto
from modelo.rede import Rede
from modelo.excecoes import EstoqueError


class AbaProdutos(QWidget):
    """Interface de manutenção de produtos."""

    def __init__(
        self,
        rede: Rede,
        parent: QWidget | None = None
    ) -> None:
        super().__init__(parent)

        self.rede = rede
        self._codigo_em_edicao: str | None = None

        self._criar_interface()
        self._atualizar_tabela()

    def _criar_interface(self) -> None:
        self.codigo_input = QLineEdit()
        self.codigo_input.setObjectName("codigoInput")

        self.nome_input = QLineEdit()
        self.nome_input.setObjectName("nomeInput")

        self.descricao_input = QLineEdit()
        self.descricao_input.setObjectName("descricaoInput")

        self.valor_input = QDoubleSpinBox()
        self.valor_input.setObjectName("valorInput")
        self.valor_input.setRange(0, 999999999)
        self.valor_input.setDecimals(2)
        self.valor_input.setPrefix("R$ ")

        formulario = QFormLayout()
        formulario.addRow("Código:", self.codigo_input)
        formulario.addRow("Nome:", self.nome_input)
        formulario.addRow("Descrição:", self.descricao_input)
        formulario.addRow("Valor:", self.valor_input)

        self.adicionar_button = QPushButton("Adicionar")
        self.adicionar_button.clicked.connect(self._adicionar_produto)

        self.salvar_button = QPushButton("Salvar edição")
        self.salvar_button.setEnabled(False)
        self.salvar_button.clicked.connect(self._editar_produto)

        self.excluir_button = QPushButton("Excluir")
        self.excluir_button.setEnabled(False)
        self.excluir_button.clicked.connect(self._excluir_produto)

        self.limpar_button = QPushButton("Limpar")
        self.limpar_button.clicked.connect(self._limpar_formulario)

        botoes = QHBoxLayout()
        botoes.addWidget(self.adicionar_button)
        botoes.addWidget(self.salvar_button)
        botoes.addWidget(self.excluir_button)
        botoes.addWidget(self.limpar_button)

        self.tabela = QTableWidget(0, 4)
        self.tabela.setObjectName("tabelaProdutos")
        self.tabela.setHorizontalHeaderLabels(
            ["Código", "Nome", "Descrição", "Valor"]
        )

        self.tabela.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.tabela.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )
        self.tabela.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        cabecalho = self.tabela.horizontalHeader()
        cabecalho.setSectionResizeMode(
            0, QHeaderView.ResizeMode.ResizeToContents
        )
        cabecalho.setSectionResizeMode(
            1, QHeaderView.ResizeMode.ResizeToContents
        )
        cabecalho.setSectionResizeMode(
            2, QHeaderView.ResizeMode.Stretch
        )
        cabecalho.setSectionResizeMode(
            3, QHeaderView.ResizeMode.ResizeToContents
        )

        self.tabela.itemSelectionChanged.connect(
            self._selecionar_produto
        )

        layout = QVBoxLayout(self)
        layout.addLayout(formulario)
        layout.addLayout(botoes)
        layout.addWidget(self.tabela)

    def _adicionar_produto(self) -> None:
        codigo = self.codigo_input.text().strip()

        if any(
            produto.codigo == codigo
            for produto in self.rede.produtos
        ):
            self._mostrar_erro(
                "Já existe um produto com esse código."
            )
            return

        try:
            produto = self._produto_do_formulario(codigo)

            self.rede.adicionar_produto(produto)

            self._atualizar_tabela()
            self._limpar_formulario()

        except EstoqueError as erro:
            self._mostrar_erro(str(erro))

    def _editar_produto(self) -> None:
        if self._codigo_em_edicao is None:
            return

        produto = next(
            (
                item
                for item in self.rede.produtos
                if item.codigo == self._codigo_em_edicao
            ),
            None
        )

        if produto is None:
            self._mostrar_erro("Produto não encontrado.")
            return

        try:
            atualizado = self._produto_do_formulario(
                produto.codigo
            )

            produto.nome = atualizado.nome
            produto.descricao = atualizado.descricao
            produto.valor = atualizado.valor

            self._atualizar_tabela()
            self._limpar_formulario()

        except EstoqueError as erro:
            self._mostrar_erro(str(erro))

    def _excluir_produto(self) -> None:
        if self._codigo_em_edicao is None:
            self._mostrar_erro(
                "Selecione um produto para excluir."
            )
            return

        resposta = QMessageBox.question(
            self,
            "Confirmar exclusão",
            f"Deseja excluir o produto {self._codigo_em_edicao}?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if resposta != QMessageBox.StandardButton.Yes:
            return

        produto = next(
            (
                item
                for item in self.rede.produtos
                if item.codigo == self._codigo_em_edicao
            ),
            None
        )

        if produto is None:
            self._mostrar_erro("Produto não encontrado.")
            return

        try:
            self.rede.remover_produto(produto)

            self._atualizar_tabela()
            self._limpar_formulario()

        except EstoqueError as erro:
            self._mostrar_erro(str(erro))

    def _produto_do_formulario(self, codigo: str) -> Produto:
        return Produto(
            codigo=codigo,
            nome=self.nome_input.text(),
            descricao=self.descricao_input.text(),
            valor=Decimal(str(self.valor_input.value())),
        )

    def _selecionar_produto(self) -> None:
        linhas = self.tabela.selectionModel().selectedRows()

        if not linhas:
            return

        codigo = self.tabela.item(
            linhas[0].row(), 0
        ).text()

        produto = next(
            (
                item
                for item in self.rede.produtos
                if item.codigo == codigo
            ),
            None
        )

        if produto is None:
            return

        self._codigo_em_edicao = codigo

        self.codigo_input.setText(produto.codigo)
        self.codigo_input.setEnabled(False)

        self.nome_input.setText(produto.nome)
        self.descricao_input.setText(produto.descricao)
        self.valor_input.setValue(float(produto.valor))

        self.adicionar_button.setEnabled(False)
        self.salvar_button.setEnabled(True)
        self.excluir_button.setEnabled(True)

    def _atualizar_tabela(self) -> None:
        produtos = self.rede.produtos

        self.tabela.setRowCount(len(produtos))

        for linha, produto in enumerate(produtos):
            valores = (
                produto.codigo,
                produto.nome,
                produto.descricao,
                f"{produto.valor:.2f}",
            )

            for coluna, valor in enumerate(valores):
                item = QTableWidgetItem(valor)
                item.setFlags(
                    item.flags() & ~Qt.ItemFlag.ItemIsEditable
                )

                self.tabela.setItem(linha, coluna, item)

    def _limpar_formulario(self) -> None:
        self.tabela.clearSelection()

        self._codigo_em_edicao = None

        self.codigo_input.clear()
        self.codigo_input.setEnabled(True)

        self.nome_input.clear()
        self.descricao_input.clear()
        self.valor_input.setValue(0)

        self.adicionar_button.setEnabled(True)
        self.salvar_button.setEnabled(False)
        self.excluir_button.setEnabled(False)

    def _mostrar_erro(self, mensagem: str) -> None:
        QMessageBox.warning(
            self,
            "Dados inválidos",
            mensagem
        )


if __name__ == "__main__":
    import sys

    from PySide6.QtWidgets import QApplication, QMainWindow, QTabWidget

    app = QApplication(sys.argv)

    rede = Rede()

    janela = QMainWindow()
    janela.setWindowTitle("Controle de Estoque - Produtos")
    janela.resize(900, 600)

    abas = QTabWidget()
    abas.addTab(AbaProdutos(rede), "Produtos")

    janela.setCentralWidget(abas)
    janela.show()

    raise SystemExit(app.exec())
