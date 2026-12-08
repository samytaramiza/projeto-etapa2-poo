
# Testes de Unidade, Matriz e Filial.
import pytest

from modelo.excecoes import (
    DadosInvalidosError,
    EstoqueInsuficienteError,
    FilialSemMatrizError
)
from modelo.produtos import Produto
from modelo.unidades import Matriz, Filial, Unidade


class TestUnidades:

    # Roda antes de cada teste: monta uma rede pequena
    @pytest.fixture(autouse=True)
    def setUp(self):
        self.matriz = Matriz("Matriz Natal", "Rua A")
        self.filial1 = Filial("Filial 1", "Rua B", self.matriz)
        self.filial2 = Filial("Filial 2", "Rua C", self.matriz)
        self.outra_matriz = Matriz("Outra Matriz", "Rua D")
        self.filial3 = Filial("Filial 3", "Rua E", self.outra_matriz)
        self.produto = Produto("P1", "Camiseta", "Algodão", 49.9)

    # --- classe abstrata e dados da unidade ---
    def test_unidade_e_abstrata(self):
        with pytest.raises(TypeError):
            Unidade("a", "b", "c")

    def test_tipo_da_unidade(self):
        assert self.matriz.tipo == "Matriz"
        assert self.filial1.tipo == "Filial"

    def test_nome_vazio(self):
        with pytest.raises(DadosInvalidosError):
            Matriz("", "Rua A")

    def test_endereco_vazio(self):
        with pytest.raises(DadosInvalidosError):
            Matriz("Matriz", "   ")

    # --- vínculo entre matriz e filial ---
    def test_filial_sem_matriz(self):
        with pytest.raises(FilialSemMatrizError):
            Filial("Sem matriz", "Rua F", None)

    def test_filial_fica_na_lista_da_matriz(self):
        assert self.filial1 in self.matriz.filiais
        assert self.filial2 in self.matriz.filiais
        assert self.filial3 not in self.matriz.filiais

    def test_remover_filial_que_nao_pertence(self):
        with pytest.raises(DadosInvalidosError):
            self.matriz.remover_filial(self.filial3)

    # --- estoque ---
    def test_entrada_e_quantidade(self):
        self.matriz.entrada(self.produto, 100)
        assert self.matriz.quantidade_de(self.produto) == 100

    def test_quantidade_de_produto_sem_estoque(self):
        assert self.filial1.quantidade_de(self.produto) == 0

    def test_entrada_quantidade_zero(self):
        with pytest.raises(DadosInvalidosError):
            self.matriz.entrada(self.produto, 0)

    def test_retirar(self):
        self.matriz.entrada(self.produto, 100)
        self.matriz.retirar(self.produto, 30)
        assert self.matriz.quantidade_de(self.produto) == 70

    def test_retirar_mais_do_que_tem(self):
        self.matriz.entrada(self.produto, 10)

        with pytest.raises(EstoqueInsuficienteError):
            self.matriz.retirar(self.produto, 11)

        # O estoque não pode ter mudado
        assert self.matriz.quantidade_de(self.produto) == 10

    def test_retirar_produto_que_nao_tem(self):
        with pytest.raises(EstoqueInsuficienteError):
            self.filial1.retirar(self.produto, 1)

    # --- consolidado ---
    def test_consolidado_da_matriz_soma_as_filiais(self):
        self.matriz.entrada(self.produto, 100)
        self.filial1.entrada(self.produto, 30)
        self.filial2.entrada(self.produto, 20)

        assert self.matriz.estoque_consolidado() == {self.produto: 150}

    def test_consolidado_da_filial_e_so_o_dela(self):
        self.matriz.entrada(self.produto, 100)
        self.filial1.entrada(self.produto, 30)

        assert self.filial1.estoque_consolidado() == {self.produto: 30}

    # --- quem pode transferir para quem ---
    def test_matriz_transfere_para_sua_filial(self):
        assert self.matriz.pode_transferir_para(self.filial1) is True

    def test_matriz_nao_transfere_para_filial_de_outra_matriz(self):
        assert self.matriz.pode_transferir_para(self.filial3) is False

    def test_filial_transfere_para_a_matriz(self):
        assert self.filial1.pode_transferir_para(self.matriz) is True

    def test_filial_transfere_para_outra_filial_da_mesma_matriz(self):
        assert self.filial1.pode_transferir_para(self.filial2) is True

    def test_filial_nao_transfere_para_ela_mesma(self):
        assert self.filial1.pode_transferir_para(self.filial1) is False

    def test_filial_nao_transfere_para_filial_de_outra_matriz(self):
        assert self.filial1.pode_transferir_para(self.filial3) is False

    # --- exclusão ---
    def test_matriz_com_filiais_nao_pode_ser_excluida(self):
        assert self.matriz.pode_ser_excluida() is False

    def test_matriz_sem_filiais_pode_ser_excluida(self):
        sozinha = Matriz("Sozinha", "Rua G")
        assert sozinha.pode_ser_excluida() is True

    def test_filial_pode_ser_excluida(self):
        assert self.filial1.pode_ser_excluida() is True
