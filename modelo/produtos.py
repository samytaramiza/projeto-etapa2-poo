"""Modelos de produto e item de estoque."""

from decimal import Decimal, InvalidOperation


class Produto:
    """Produto identificado por um código único."""

    def __init__(
        self,
        codigo: str,
        nome: str,
        descricao: str,
        valor: Decimal | int | float,
    ) -> None:
        self._codigo = self._validar_texto(codigo, "código")
        self.nome = nome
        self.descricao = descricao
        self.valor = valor

    @staticmethod
    def _validar_texto(valor: str, campo: str) -> str:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"O {campo} não pode ficar vazio.")
        return valor.strip()

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        self._nome = self._validar_texto(valor, "nome")

    @property
    def descricao(self) -> str:
        return self._descricao

    @descricao.setter
    def descricao(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise ValueError("A descrição deve ser um texto.")
        self._descricao = valor.strip()

    @property
    def valor(self) -> Decimal:
        return self._valor

    @valor.setter
    def valor(self, valor: Decimal | int | float) -> None:
        if isinstance(valor, bool):
            raise ValueError("O valor deve ser um número não negativo.")
        try:
            valor_decimal = Decimal(str(valor))
        except (InvalidOperation, ValueError):
            raise ValueError("O valor deve ser um número não negativo.") from None
        if not valor_decimal.is_finite() or valor_decimal < 0:
            raise ValueError("O valor deve ser um número não negativo.")
        self._valor = valor_decimal

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Produto):
            return NotImplemented
        return self.codigo == outro.codigo

    def __hash__(self) -> int:
        return hash(self.codigo)

    def __str__(self) -> str:
        return f"{self.codigo} - {self.nome} (R$ {self.valor:.2f})"


class ItemEstoque:
    """Associa um produto à quantidade mantida em uma unidade."""

    def __init__(self, produto: Produto, quantidade: int = 0) -> None:
        if not isinstance(produto, Produto):
            raise TypeError("O item de estoque deve estar associado a um Produto.")
        self._produto = produto
        self._quantidade = self._validar_quantidade(quantidade)

    @staticmethod
    def _validar_quantidade(quantidade: int) -> int:
        if isinstance(quantidade, bool) or not isinstance(quantidade, int):
            raise ValueError("A quantidade deve ser um número inteiro.")
        if quantidade < 0:
            raise ValueError("A quantidade inicial não pode ser negativa.")
        return quantidade

    @staticmethod
    def _validar_movimentacao(quantidade: int) -> int:
        if isinstance(quantidade, bool) or not isinstance(quantidade, int):
            raise ValueError("A quantidade deve ser um número inteiro.")
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        return quantidade

    @property
    def produto(self) -> Produto:
        return self._produto

    @property
    def quantidade(self) -> int:
        return self._quantidade

    def adicionar(self, quantidade: int) -> None:
        """Acrescenta uma quantidade positiva ao estoque."""
        self._quantidade += self._validar_movimentacao(quantidade)

    def remover(self, quantidade: int) -> None:
        """Remove uma quantidade disponível ou mantém o estoque inalterado."""
        quantidade_validada = self._validar_movimentacao(quantidade)
        if quantidade_validada > self._quantidade:
            raise ValueError(
                f"Estoque insuficiente de {self.produto.nome}: "
                f"disponível {self.quantidade}, solicitado {quantidade_validada}."
            )
        self._quantidade -= quantidade_validada