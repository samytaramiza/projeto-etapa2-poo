
from dataclasses import dataclass
from datetime import datetime

from .produtos import Produto
from .unidades import Unidade, Filial
from .excecoes import (
    DadosInvalidosError,
    ExclusaoNaoPermitidaError,
    ProdutoNaoEncontradoError,
    EstoqueInsuficienteError,
    TransferenciaInvalidaError,
)


# Registro imutável de uma transferência.
@dataclass(frozen=True)
class Transferencia:
    produto: Produto
    quantidade: int
    origem: Unidade
    destino: Unidade
    data_hora: datetime


# Gerencia as operações da rede de lojas.
class Rede:

    def __init__(self) -> None:
        self._unidades: list[Unidade] = []
        self._produtos: list[Produto] = []
        self._historico: list[Transferencia] = []

    @property
    def unidades(self) -> tuple[Unidade, ...]:
        return tuple(self._unidades)

    @property
    def produtos(self) -> tuple[Produto, ...]:
        return tuple(self._produtos)

    @property
    def historico(self) -> tuple[Transferencia, ...]:
        return tuple(self._historico)

    # Cadastra uma matriz ou filial.
    def adicionar_unidade(self, unidade: Unidade) -> None:
        if not isinstance(unidade, Unidade):
            raise DadosInvalidosError("Unidade inválida.")

        if unidade in self._unidades:
            raise DadosInvalidosError("Unidade já cadastrada.")

        if isinstance(unidade, Filial):
            if unidade.matriz not in self._unidades:
                unidade.matriz.remover_filial(unidade)
                raise DadosInvalidosError(
                    "Cadastre primeiro a matriz."
                )
        self._unidades.append(unidade)

    # Exclui uma unidade, respeitando as regras.
    def remover_unidade(self, unidade: Unidade) -> None:
        if unidade not in self._unidades:
            raise DadosInvalidosError(
                "Unidade não cadastrada."
            )

        if not unidade.pode_ser_excluida():
            raise ExclusaoNaoPermitidaError(
                "Unidade possui filiais vinculadas."
            )

        if unidade.estoque_proprio():
            raise ExclusaoNaoPermitidaError(
                "A unidade ainda possui produtos em estoque."
            )

        if isinstance(unidade, Filial):
            unidade.matriz.remover_filial(unidade)

        self._unidades.remove(unidade)

    # Cadastra um produto.
    def adicionar_produto(self, produto: Produto) -> None:
        if not isinstance(produto, Produto):
            raise DadosInvalidosError("Produto inválido.")

        if produto in self._produtos:
            raise DadosInvalidosError(
                "Produto já cadastrado."
            )

        self._produtos.append(produto)

    # Exclui um produto.
    def remover_produto(self, produto: Produto) -> None:
        if produto not in self._produtos:
            raise ProdutoNaoEncontradoError(
                "Produto não cadastrado."
            )

        # Impede excluir produtos ainda presentes no estoque.
        for unidade in self._unidades:
            if unidade.quantidade_de(produto) > 0:
                raise ExclusaoNaoPermitidaError(
                    "Produto possui unidades em estoque."
                )

        self._produtos.remove(produto)

    # Registra a entrada de produtos em uma unidade.
    def registrar_entrada(
        self,
        unidade: Unidade,
        produto: Produto,
        quantidade: int
    ) -> None:

        if unidade not in self._unidades:
            raise DadosInvalidosError(
                "Unidade não cadastrada."
            )

        if produto not in self._produtos:
            raise ProdutoNaoEncontradoError(
                "Produto não cadastrado."
            )

        if (
            type(quantidade) is not int
            or quantidade <= 0
        ):
            raise DadosInvalidosError(
                "A quantidade deve ser um inteiro maior que zero."
            )

        unidade.entrada(produto, quantidade)

    # Transfere produtos entre duas unidades.
    def transferir(
        self,
        origem: Unidade,
        destino: Unidade,
        produto: Produto,
        quantidade: int
    ) -> Transferencia:

        # Verifica a quantidade solicitada.
        if (
            type(quantidade) is not int
            or quantidade <= 0
        ):
            raise TransferenciaInvalidaError(
                "A quantidade deve ser um inteiro maior que zero."
            )

        # Impede transferência para a própria unidade.
        if origem is destino:
            raise TransferenciaInvalidaError(
                "Origem e destino devem ser diferentes."
            )

        # Confere se as unidades estão cadastradas.
        if (
            origem not in self._unidades
            or destino not in self._unidades
        ):
            raise TransferenciaInvalidaError(
                "Origem ou destino não cadastrado."
            )

        # Confere se o produto está cadastrado.
        if produto not in self._produtos:
            raise ProdutoNaoEncontradoError(
                "Produto não cadastrado."
            )

        # Consulta a regra definida pela classe da origem.
        if not origem.pode_transferir_para(destino):
            raise TransferenciaInvalidaError(
                "Transferência não permitida entre essas unidades."
            )

        # Verifica a disponibilidade antes de alterar o estoque.
        if origem.quantidade_de(produto) < quantidade:
            raise EstoqueInsuficienteError(
                "Estoque insuficiente para transferência."
            )

        # Executa a movimentação após todas as validações.
        origem.retirar(produto, quantidade)
        destino.entrada(produto, quantidade)

        # Registra a transferência realizada.
        transferencia = Transferencia(
            produto=produto,
            quantidade=quantidade,
            origem=origem,
            destino=destino,
            data_hora=datetime.now()
        )

        self._historico.append(transferencia)

        return transferencia
