# Projeto Final POO: Estoque Matriz e Filiais

# Sistema de Gerenciamento de Estoque

## Descrição

Projeto desenvolvido em Python com PySide6 para gerenciar
o estoque de uma rede de unidades composta por uma matriz
e suas filiais.

O sistema permite organizar produtos, unidades, entradas
de estoque, transferências e consultas.

## Tecnologias utilizadas

- Python
- PySide6
- Programação Orientada a Objetos
- Git e GitHub

## Estrutura do projeto

```text
projeto/
├── interface/
│   ├── __init__.py
│   ├── janela_principal.py
│   ├── aba_produtos.py
│   ├── aba_unidades.py
│   ├── aba_consulta.py
│   └── aba_historico.py
├── modelo/
│   ├── __init__.py
│   ├── rede.py
│   ├── unidades.py
│   ├── produtos.py
│   └── excecoes.py
├── cargainicial.py
├── main.py
├── README.md
├── requirements.txt
└── tests/
    ├── test_produtos.py
    └── test_unidades.py
```

## Instalação

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta do projeto:

```bash
cd projeto
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Caso o arquivo requirements.txt ainda não esteja
preenchido, instale o PySide6:

```bash
pip install PySide6
```

## Execução

Para iniciar o sistema, execute:

```bash
python main.py
```

## Funcionalidades

- Cadastro e consulta de produtos.
- Cadastro de matriz e filiais.
- Consulta do estoque de uma unidade.
- Consulta do estoque consolidado da matriz.
- Visualização do histórico de transferências.
- Interface gráfica com abas.

## Equipe

Projeto desenvolvido como atividade acadêmica,
com divisão de tarefas entre os integrantes da equipe.
