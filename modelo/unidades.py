from abc import ABC, abstractmethod

from modelo.excecoes import (
    DadosInvalidosError,
    EstoqueInsuficienteError,
    FilialSemMatrizError
)
from modelo.produtos import Produto, ItemEstoque


class Unidade(ABC):
    def __init__(self, nome: str, endereco: str, tipo: str) -> None:
        self.nome = nome
        self.endereco = endereco
        self._tipo = tipo
        # itens em estoque: {produto: ItemEstoque}
        self._itens: dict[Produto, ItemEstoque] = {}

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise DadosInvalidosError("O nome da unidade não pode ficar vazio.")
        self._nome = valor.strip()

    @property
    def endereco(self) -> str:
        return self._endereco

    @endereco.setter
    def endereco(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise DadosInvalidosError("O endereço da unidade não pode ficar vazio.")
        self._endereco = valor.strip()

    # texto 'Matriz' ou 'Filial', usado pela interface
    @property
    def tipo(self) -> str:
        return self._tipo

    # lança qtd (maior que zero) do produto no estoque da unidade
    def entrada(self, produto: Produto, qtd: int) -> None:
        if qtd <= 0:
            raise DadosInvalidosError("A quantidade deve ser maior que zero.")
        if produto not in self._itens:
            self._itens[produto] = ItemEstoque(produto)
        self._itens[produto].adicionar(qtd)

    # retira qtd do estoque; levanta EstoqueInsuficienteError se faltar
    def retirar(self, produto: Produto, qtd: int) -> None:
        if qtd <= 0:
            raise DadosInvalidosError("A quantidade deve ser maior que zero.")
        disponivel = self.quantidade_de(produto)
        if disponivel < qtd:
            raise EstoqueInsuficienteError(
                f"{self._nome} não tem {qtd} de {produto.nome} em estoque "
                f"(disponível: {disponivel}).")
        self._itens[produto].remover(qtd)

    # quantidade do produto no estoque próprio (0 se não houver)
    def quantidade_de(self, produto: Produto) -> int:
        if produto not in self._itens:
            return 0
        return self._itens[produto].quantidade

    # produtos e quantidades só desta unidade: {produto: quantidade}
    def estoque_proprio(self) -> dict[Produto, int]:
        estoque: dict[Produto, int] = {}
        for produto, item in self._itens.items():
            if item.quantidade > 0:
                estoque[produto] = item.quantidade
        return estoque

    # a matriz soma as filiais; a filial só o seu
    @abstractmethod
    def estoque_consolidado(self) -> dict[Produto, int]:
        pass

    # diz se esta unidade pode transferir para o destino
    @abstractmethod
    def pode_transferir_para(self, destino: 'Unidade') -> bool:
        pass

    # diz se a unidade pode ser excluída da rede
    @abstractmethod
    def pode_ser_excluida(self) -> bool:
        pass

    def __str__(self) -> str:
        return f"{self._nome} ({self._tipo})"


class Matriz(Unidade):
    def __init__(self, nome: str, endereco: str) -> None:
        super().__init__(nome, endereco, "Matriz")
        self._filiais: list["Filial"] = []

    # cópia da lista de filiais vinculadas
    @property
    def filiais(self) -> list["Filial"]:
        return list(self._filiais)

    def adicionar_filial(self, filial: 'Filial') -> None:
        if not isinstance(filial, Filial):
            raise DadosInvalidosError("Filial inválida.")

        if filial.matriz is not self:
            raise DadosInvalidosError(
                "A filial não pertence a esta matriz."
        )

        if filial not in self._filiais:
            self._filiais.append(filial)

    def remover_filial(self, filial: 'Filial') -> None:
        if not isinstance(filial, Filial):
            raise DadosInvalidosError(
                "A filial não pertence a esta matriz."
        )

        if filial not in self._filiais or filial.matriz is not self:
            raise DadosInvalidosError(
                "A filial não pertence a esta matriz."
        )

        self._filiais.remove(filial)

    # estoque da matriz somado ao estoque de todas as filiais
    def estoque_consolidado(self) -> dict[Produto, int]:
        total = self.estoque_proprio()
        for filial in self._filiais:
            for produto, qtd in filial.estoque_consolidado().items():
                if produto in total:
                    total[produto] += qtd
                else:
                    total[produto] = qtd
        return total

    # a matriz transfere para qualquer filial vinculada a ela
    def pode_transferir_para(self, destino: Unidade) -> bool:
        return destino in self._filiais

    # matriz com filiais não pode ser excluída
    def pode_ser_excluida(self) -> bool:
        return len(self._filiais) == 0


class Filial(Unidade):
    def __init__(self, nome: str, endereco: str, matriz: Matriz) -> None:
        if matriz is None:
            raise FilialSemMatrizError(
                "Uma filial deve estar vinculada a uma matriz."
            )

        if not isinstance(matriz, Matriz):
            raise DadosInvalidosError(
                "A matriz responsável deve ser uma instância de Matriz."
            )

        super().__init__(nome, endereco, "Filial")
        self._matriz = matriz
        matriz.adicionar_filial(self)

    @property
    def matriz(self) -> Matriz:
        return self._matriz

    # a filial consolida só o seu estoque
    def estoque_consolidado(self) -> dict[Produto, int]:
        return self.estoque_proprio()

    # a filial transfere para a sua matriz ou para outra filial da mesma matriz
    def pode_transferir_para(self, destino: Unidade) -> bool:
        if destino is self:
            return False
        if destino is self._matriz:
            return True
        return destino in self._matriz.filiais

    def pode_ser_excluida(self) -> bool:
        return True