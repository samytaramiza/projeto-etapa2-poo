# Casos de uso

# Casos de uso

Este documento descreve os seis casos de uso principais do sistema de gerenciamento de estoque de uma matriz e suas filiais. As funcionalidades abrangem o gerenciamento de unidades e produtos, o registro de entradas, a transferência de estoque, a consulta de saldos e a visualização do histórico de transferências.

## Diagrama de casos de uso

![Diagrama de casos de uso](img/diagrama_casos_de_uso.png)

## F1 — Gerenciar unidades

**Ator:** Operador de estoque.

**Objetivo:** Cadastrar, editar e excluir a matriz e suas filiais.

**Pré-condições:** O operador está usando o sistema. Para cadastrar uma filial, a matriz à qual ela será vinculada já existe.

**Fluxo principal:**
1. O operador escolhe incluir, editar ou excluir uma unidade.
2. Para incluir ou editar, informa nome, endereço e tipo.
3. Se a unidade for filial, seleciona a matriz correspondente.
4. O sistema valida os dados e grava a alteração.
5. O sistema confirma a operação e atualiza a lista de unidades.

**Fluxos alternativos ou de exceção:**
- Se faltar um campo obrigatório, o sistema informa o campo inválido e não grava a operação.
- Se não houver matriz válida para a filial, o sistema informa que a filial não pode ser criada sem vínculo.
- Se o operador tentar excluir uma matriz com filiais vinculadas, o sistema recusa a exclusão e mantém os dados.

## F2 — Gerenciar produtos

**Ator:** Operador de estoque.

**Objetivo:** Cadastrar, editar e excluir produtos do catálogo.

**Pré-condições:** O operador está usando o sistema.

**Fluxo principal:**
1. O operador escolhe incluir, editar ou excluir um produto.
2. Para incluir, informa código, nome, descrição e valor; para editar, altera nome, descrição e valor do produto selecionado.
3. O sistema valida os campos, incluindo nome não vazio e valor não negativo.
4. O sistema grava a alteração e atualiza a lista.

**Fluxos alternativos ou de exceção:**
- Se o código já estiver cadastrado, o sistema informa a duplicidade e não cria outro produto.
- Se o nome estiver vazio ou o valor for inválido, o sistema informa o erro e preserva o cadastro.
- Se nenhuma linha estiver selecionada para edição ou exclusão, o sistema solicita que um produto seja selecionado.
- Se o operador cancelar a confirmação de exclusão, o cadastro é mantido.

## F3 — Registrar entrada de estoque

**Ator:** Operador de estoque.

**Objetivo:** Acrescentar unidades de um produto ao estoque de uma unidade.

**Pré-condições:** A unidade e o produto estão cadastrados.

**Fluxo principal:**
1. O operador seleciona a unidade e o produto.
2. Informa uma quantidade inteira maior que zero.
3. O sistema adiciona a quantidade ao item de estoque daquela unidade.
4. O sistema confirma a entrada e exibe o saldo atualizado.

**Fluxos alternativos ou de exceção:**
- Se unidade ou produto não existir, o sistema informa o cadastro ausente e não altera o estoque.
- Se a quantidade for zero, negativa ou não inteira, o sistema rejeita a entrada sem alterar o saldo.

## F4 — Transferir estoque

**Ator:** Operador de estoque.

**Objetivo:** Mover unidades de um produto entre unidades da mesma rede.

**Pré-condições:** Origem, destino e produto estão cadastrados; origem e destino são diferentes e pertencem à mesma matriz.

**Fluxo principal:**
1. O operador seleciona origem, destino e produto.
2. Informa quantidade inteira maior que zero.
3. O sistema valida a relação entre as unidades e a disponibilidade na origem.
4. O sistema subtrai a quantidade da origem e soma ao destino atomicamente.
5. O sistema registra data e hora, produto, quantidade, origem e destino.
6. O sistema confirma a transferência e exibe os saldos atualizados.

**Fluxos alternativos ou de exceção:**
- Se origem e destino forem iguais, a operação é rejeitada.
- Se as unidades não pertencerem à mesma matriz, a operação é rejeitada.
- Se a quantidade for inválida ou a origem não tiver saldo suficiente, nenhum dos estoques é alterado e o sistema informa o motivo.

## F5 — Consultar estoque

**Ator:** Operador de estoque ou gerente da rede.

**Objetivo:** Consultar saldo por unidade ou o consolidado de uma matriz.

**Pré-condições:** A unidade ou matriz selecionada está cadastrada.

**Fluxo principal:**
1. O ator seleciona uma unidade ou matriz.
2. O sistema exibe os produtos e suas quantidades.
3. Para uma matriz, o sistema soma o estoque próprio e o de todas as filiais vinculadas.

**Fluxos alternativos ou de exceção:**
- Se a unidade não for encontrada, o sistema informa que não há dados para exibir.
- Produtos sem saldo podem ser exibidos com quantidade zero.

## F6 — Consultar histórico de transferências

**Ator:** Operador de estoque ou gerente da rede.

**Objetivo:** Consultar as transferências realizadas pela rede.

**Pré-condições:** O ator está usando o sistema.

**Fluxo principal:**
1. O ator abre o histórico de transferências.
2. O sistema lista data e hora, produto, quantidade, origem e destino de cada transferência registrada.
3. O ator consulta os registros apresentados.

**Fluxos alternativos ou de exceção:**
- Se ainda não houver transferências, o sistema informa que o histórico está vazio.