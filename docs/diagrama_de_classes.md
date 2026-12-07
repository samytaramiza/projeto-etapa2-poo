Diagrama de classes
O diagrama separa as classes já implementadas nesta branch das classes de domínio previstas nos requisitos, mas ainda não disponíveis no repositório. As classes de borda tracejada são planejamento, não código entregue; o grupo deve reconciliar essa parte ao integrar as branches dos demais integrantes.

Unable to render rich display

Parse error on line 100:
...Def planejada stroke-dasharray: 5 5,stro
-----------------------^
Expecting 'NEWLINE', 'EOF', 'LABEL', 'SPACE', 'ALPHA', 'COMMA', 'STYLE', 'NUM', 'COLON', 'UNIT', 'BRKT', 'PCT', got 'MINUS'

For more information, see https://docs.github.com/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams#creating-mermaid-diagrams

classDiagram
    class Produto {
        -str _codigo
        -str _nome
        -str _descricao
        -Decimal _valor
        +codigo str
        +nome str
        +descricao str
        +valor Decimal
        +__eq__(outro) bool
        +__hash__() int
        +__str__() str
    }

    class ItemEstoque {
        -Produto _produto
        -int _quantidade
        +produto Produto
        +quantidade int
        +adicionar(quantidade) None
        +remover(quantidade) None
    }

    class EstoqueError {
        <<planejada exception>>
    }
    class TransferenciaInvalidaError {
        <<planejada exception>>
    }
    class ProdutoNaoEncontradoError {
        <<planejada exception>>
    }
    class FilialSemMatrizError {
        <<planejada exception>>
    }
    class EstoqueInsuficienteError {
        <<planejada exception>>
    }

    EstoqueError <|-- TransferenciaInvalidaError
    EstoqueError <|-- ProdutoNaoEncontradoError
    EstoqueError <|-- FilialSemMatrizError
    EstoqueError <|-- EstoqueInsuficienteError
    ItemEstoque --> "1" Produto : produto
    ItemEstoque ..> ValueError : remover sem saldo

    class Unidade {
        <<abstract, planejada>>
        -str nome
        -str endereco
        -dict~str, ItemEstoque~ _estoque
        +estoque_consolidado()* dict
        +pode_transferir_para(destino)* bool
    }
    class Matriz {
        <<planejada>>
        -list~Filial~ filiais
        +estoque_consolidado() dict
        +pode_transferir_para(destino) bool
    }
    class Filial {
        <<planejada>>
        -Matriz matriz
        +estoque_consolidado() dict
        +pode_transferir_para(destino) bool
    }
    class Transferencia {
        <<planejada>>
        -datetime data_hora
        -Produto produto
        -int quantidade
        -Unidade origem
        -Unidade destino
    }

    Unidade <|-- Matriz
    Unidade <|-- Filial
    Matriz o-- "0..*" Filial : agrega
    Unidade *-- "0..*" ItemEstoque : compõe
    Transferencia --> "1" Unidade : origem
    Transferencia --> "1" Unidade : destino
    Transferencia --> "1" Produto

    class AbaProdutos {
        <<QWidget>>
        -dict~str, Produto~ _produtos
        -str _codigo_em_edicao
        -_criar_interface()
        -_adicionar_produto()
        -_editar_produto()
        -_excluir_produto()
        -_limpar_formulario()
        -_atualizar_tabela()
        -_produto_do_formulario(codigo) Produto
        -_selecionar_produto()
        -_mostrar_erro(mensagem)
    }
    AbaProdutos ..> Produto : cria e edita
    classDef planejada stroke-dasharray: 5 5,stroke:#777,color:#777;
    class Unidade,Matriz,Filial,Transferencia,EstoqueError,TransferenciaInvalidaError,ProdutoNaoEncontradoError,FilialSemMatrizError,EstoqueInsuficienteError planejada
Relacionamentos e decisões
Produto é identificado por código imutável. Igualdade e hash usam esse código, permitindo comparar produtos sem depender da descrição ou do valor.
ItemEstoque mantém uma referência a Produto e controla seu próprio saldo. Adicionar/remover exige quantidade inteira positiva; uma remoção sem saldo lança ValueError antes de modificar a quantidade.
No modelo planejado, Unidade é abstrata; Matriz agrega zero ou mais Filial, e ambas herdam estoque e regras comuns. Uma matriz consolida o estoque de si própria e das filiais; uma filial consolida apenas o próprio.
Unidade compõe os itens do seu estoque. Transferencia registra associações à origem, ao destino e ao produto.
A hierarquia tracejada de EstoqueError e suas quatro derivadas é a hierarquia exigida para o domínio completo, mas ainda não existe no código desta branch. ItemEstoque.remover lança ValueError quando a quantidade excede o saldo.
Classes disponíveis nesta branch
Classe	Estado	Responsabilidade
Produto	Implementada	Validar e representar os dados do catálogo.
ItemEstoque	Implementada	Associar produto e quantidade, com entradas e saídas seguras.
AbaProdutos	Implementada	Apresentar cadastro, edição e exclusão na interface Qt.
Unidade, Matriz, Filial, Transferencia	Planejadas	Representar unidades, rede de filiais e histórico conforme requisitos.