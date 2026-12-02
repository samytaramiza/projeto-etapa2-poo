"""Exceções do domínio do sistema de estoque (matriz e filiais)."""


class EstoqueError(Exception):
    """Exceção-base de todos os erros do projeto."""


class EstoqueInsuficienteError(EstoqueError):
    """A unidade não tem a quantidade solicitada do produto."""


class TransferenciaInvalidaError(EstoqueError):
    """A transferência viola uma regra (quantidade, origem e destino...)."""


class ProdutoNaoEncontradoError(EstoqueError):
    """O produto informado não existe no cadastro."""


class FilialSemMatrizError(EstoqueError):
    """Filial criada sem estar vinculada a uma matriz."""


class DadosInvalidosError(EstoqueError):
    """Dado informado inválido (campo vazio, valor negativo...)."""


class ExclusaoNaoPermitidaError(EstoqueError):
    """A exclusão viola uma regra de negócio."""