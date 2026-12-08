from dataclasses import dataclass
from datetime import datetime

# object sendo utilizado temporariamente, pois não foi definido o tipo de produto, origem e destino.
# Representa  o registro de uma transferência
@dataclass(frozen=True)
class Transferencia:
    produto: object
    quantidade: int
    origem: object
    destino: object
    data_hora: datetime

class Rede:

    # Construtor da classe Rede
    def __init__(self) -> None:
        self._unidades: list = []
        self._produtos: list = []
        self._historico: list = []

    # Permite consultar as unidades cadastradas
    @property
    def unidades(self) -> tuple:
        return tuple(self._unidades)
    
    # Permite consultar os produtos cadastrados
    @property
    def produtos(self) -> tuple:
        return tuple(self._produtos)

    # Permite consultar o histórico de transferências
    @property
    def historico(self) -> tuple[Transferencia, ...]:
        return tuple(self._historico)

rede = Rede()

print(rede.unidades)
print(rede.produtos)
print(rede.historico)
