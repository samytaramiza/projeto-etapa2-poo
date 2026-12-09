# Diagrama de Classes

O diagrama apresenta a estrutura do sistema de gerenciamento de estoque, incluindo suas classes, atributos, métodos e relacionamentos.

## Diagrama completo

![Diagrama de Classes](img/diagrama_de_classes.png)

## Relacionamentos

- **Herança:** Matriz e Filial herdam de Unidade.
- **Agregação:** Matriz mantém uma coleção de Filiais.
- **Composição:** Unidade contém seus ItensEstoque.
- **Associação:** ItemEstoque relaciona-se com Produto.
- **Associação:** Rede gerencia Unidades, Produtos e Transferências.

## Hierarquia de exceções

EstoqueError é a classe-base das exceções específicas do sistema:

- DadosInvalidosError;
- EstoqueInsuficienteError;
- ExclusaoNaoPermitidaError;
- FilialSemMatrizError;
- ProdutoNaoEncontradoError;
- TransferenciaInvalidaError.