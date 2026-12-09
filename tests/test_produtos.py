from decimal import Decimal

import pytest # type: ignore

from modelo.excecoes import (DadosInvalidosError, EstoqueInsuficienteError)

from modelo.produtos import ItemEstoque, Produto

def criar_produto(
    codigo: str = "P001",
    nome: str = "Caderno",
    descricao: str = "Caderno universitário",
    valor: Decimal | int | float = Decimal("19.90"),
) -> Produto:
    return Produto(codigo, nome, descricao, valor)


def test_produto_normaliza_textos_e_converte_valor_para_decimal() -> None:
    produto = Produto(" P001 ", " Caderno ", " 100 folhas ", 19.9)

    assert produto.codigo == "P001"
    assert produto.nome == "Caderno"
    assert produto.descricao == "100 folhas"
    assert produto.valor == Decimal("19.9")


@pytest.mark.parametrize("nome", ["", " ", None])
def test_produto_rejeita_nome_vazio(nome: str | None) -> None:
    with pytest.raises(DadosInvalidosError, match="nome"):
        criar_produto(nome=nome)  # type: ignore[arg-type]


@pytest.mark.parametrize("valor", [-1, float("nan"), float("inf"), True, "abc"])
def test_produto_rejeita_valor_invalido(valor: object) -> None:
    with pytest.raises(DadosInvalidosError, match="valor"):
        criar_produto(valor=valor)  # type: ignore[arg-type]


def test_produto_valida_atualizacoes_por_propriedade() -> None:
    produto = criar_produto()

    produto.nome = "Agenda"
    produto.valor = Decimal("0")
    assert produto.nome == "Agenda"
    assert produto.valor == Decimal("0")

    with pytest.raises(DadosInvalidosError, match="nome"):
        produto.nome = " "
    with pytest.raises(DadosInvalidosError, match="valor"):
        produto.valor = Decimal("-0.01")


def test_produtos_com_mesmo_codigo_sao_iguais_e_tem_hash_igual() -> None:
    primeiro = criar_produto(nome="Caderno")
    segundo = criar_produto(nome="Outro nome")

    assert primeiro == segundo
    assert hash(primeiro) == hash(segundo)
    assert len({primeiro, segundo}) == 1
    assert str(primeiro) == "P001 - Caderno (R$ 19.90)"


def test_codigo_do_produto_nao_pode_ser_alterado() -> None:
    produto = criar_produto()

    with pytest.raises(AttributeError):
        produto.codigo = "P002"  # type: ignore[misc]


def test_item_estoque_adiciona_e_remove_quantidades() -> None:
    item = ItemEstoque(criar_produto(), 3)

    item.adicionar(4)
    item.remover(2)

    assert item.quantidade == 5


def test_item_estoque_nao_altera_quantidade_se_remocao_exceder_saldo() -> None:
    item = ItemEstoque(criar_produto(), 2)

    with pytest.raises(EstoqueInsuficienteError, match="Estoque insuficiente"):
        item.remover(3)

    assert item.quantidade == 2


@pytest.mark.parametrize("quantidade", [0, -1, 1.5, True])
def test_movimentacao_rejeita_quantidade_invalida(quantidade: object) -> None:
    item = ItemEstoque(criar_produto(), 2)

    with pytest.raises(DadosInvalidosError):
        item.adicionar(quantidade)  # type: ignore[arg-type]


def test_item_estoque_nao_aceita_saldo_inicial_negativo() -> None:
    with pytest.raises(DadosInvalidosError, match="inicial"):
        ItemEstoque(criar_produto(), -1)