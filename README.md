
# Sistema de Gerenciamento de Estoque

Sistema desenvolvido para facilitar o controle de estoque de uma rede de lojas, permitindo cadastrar unidades e produtos, registrar entradas e transferências de mercadorias e consultar as quantidades disponíveis. O sistema busca organizar o gerenciamento dos produtos entre a matriz e suas filiais.

## Integrantes

- [Maria Aparecida de Oliveira Varela]
- [Rainara Paulino Duarte de Almeida]
- [Samyta Ramiza Vicente da Silva]
- [Gabriel Araujo Maia da Silva]

**Disciplina:** Programação Orientada a Objetos — TSI/IFRN

**Tema escolhido:** Sistema de Gerenciamento de Estoque para Matriz e Filiais

## Requisitos

- Python 3.10 ou superior
- Git
- PySide6
- Sistema operacional em que foi testado: Windows 11

## Instalação

1. Clone o repositório:

```bash
git clone <url-do-repositorio>
cd <pasta-do-projeto>
```

2. Crie e ative o ambiente virtual:

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

Para iniciar o sistema, execute:

```bash
python main.py
```

## Funcionalidades

| ID | Funcionalidade | Situação (completa / parcial) |
|---|---|---|
| F1 | Cadastro e exclusão de unidades (matriz e filiais) | Completa |
| F2 | Cadastro de produtos | Completa |
| F3 | Registro de entrada de produtos no estoque | Completa |
| F4 | Transferência de produtos entre unidades | Completa |
| F5 | Consulta do estoque individual de uma unidade | Completa |
| F6 | Consulta do estoque consolidado da matriz | Completa |
| F7 | Registro e consulta do histórico de transferências | Completa |

## Estrutura do projeto

```text
projeto/
├── dados/
│   └── carga_inicial.py
├── interface/
│   ├── janela_principal.py
│   ├── aba_produtos.py
│   ├── aba_unidades.py
│   ├── aba_consulta.py
│   ├── aba_historico.py
│   ├── aba_entrada.py
│   └── aba_transferencia.py
├── modelo/
│   ├── rede.py
│   ├── unidades.py
│   ├── produtos.py
│   └── excecoes.py
├── tests/
│   ├── test_produtos.py
│   └── test_unidades.py
├── main.py
├── README.md
└── requirements.txt
```

- **dados:** contém o carregamento dos dados iniciais do sistema.
- **interface:** reúne as janelas e abas da aplicação desenvolvidas com PySide6.
- **modelo:** contém as classes, regras de negócio e exceções do sistema.
- **tests:** contém os testes automatizados das classes do projeto.
- **main.py:** inicia a aplicação e conecta os dados à interface.

## Documentação

- Casos de uso: `docs/casos_de_uso.md`
- Diagrama de classes: `docs/diagrama_de_classes.md`

## Decisões de modelagem

O projeto utiliza Programação Orientada a Objetos para organizar as informações e as operações do sistema.

Foi criada uma classe abstrata chamada `Unidade`, que representa as características comuns das unidades. A partir dela, foram desenvolvidas as classes `Matriz` e `Filial`, que possuem comportamentos específicos.

A classe `Rede` é responsável por administrar as unidades, os produtos e o histórico de transferências. A matriz mantém o relacionamento com suas filiais, permitindo consultar o estoque consolidado de toda a rede.

Também foram utilizadas classes para representar os produtos e os itens armazenados no estoque, além de exceções específicas para tratar situações inválidas durante as operações.

## Referências e uso de ferramentas

O desenvolvimento foi realizado com Python e PySide6. Foram utilizadas ferramentas de apoio ao desenvolvimento, como Visual Studio Code e Git.

Ferramentas de Inteligência Artificial foram utilizadas como apoio para esclarecimento de dúvidas, revisão de código e orientação durante o desenvolvimento.

## Limitações conhecidas

- Os dados cadastrados são mantidos em memória e não são salvos permanentemente em um banco de dados.
- O sistema utiliza dados iniciais carregados automaticamente ao iniciar a aplicação.
- Algumas funcionalidades podem apresentar limitações de atualização das informações entre as abas.
- O sistema não possui autenticação de usuários.
