from dataclasses import dataclass
from datetime import datetime

from .produtos import Produto
from .unidades import Unidade

# object sendo utilizado temporariamente, pois não foi definido o tipo de produto, origem e destino.
# Representa  o registro de uma transferência
@dataclass(frozen=True)
class Transferencia:
    produto: Produto
    quantidade: int
    origem: Unidade
    destino: Unidade
    data_hora: datetime

class Rede:

    # Construtor da classe Rede
    def __init__(self) -> None:
        self._unidades: list = []
        self._produtos: list = []
        self._historico: list = []

    # Permite consultar as produtos cadastrados
    @property
    def produtos(self) -> tuple:
        return tuple(self._produtos)
    
    # Permite consultar oas unidades cadastradas
    @property
    def unidades(self) -> tuple:
        return tuple(self._unidades)

    # Permite consultar o histórico de transferências
    @property
    def historico(self) -> tuple[Transferencia, ...]:
        return tuple(self._historico)

