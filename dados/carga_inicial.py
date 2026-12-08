from modelo.rede import Rede
from modelo.unidades import Matriz, Filial
from modelo.produtos import Produto


# Prepara dados de exemplo para demonstrar o sistema.
def carregar_dados(rede: Rede) -> None:

    # Cria uma matriz e duas filiais.
    matriz = Matriz("Matriz Natal", "Centro, Natal")
    filial1 = Filial("Filial Parnamirim", "Centro, Parnamirim", matriz)
    filial2 = Filial("Filial Ceará-Mirim", "Centro, Ceará-Mirim", matriz)

    # Cadastra as unidades na rede.
    rede.adicionar_unidade(matriz)
    rede.adicionar_unidade(filial1)
    rede.adicionar_unidade(filial2)

    # Cria três produtos.
    arroz = Produto("P001", "Arroz", "Pacote de 1 kg", 7.50)
    feijao = Produto("P002", "Feijão", "Pacote de 1 kg", 9.00)
    cafe = Produto("P003", "Café", "Pacote de 250 g", 15.00)

    # Cadastra os produtos.
    rede.adicionar_produto(arroz)
    rede.adicionar_produto(feijao)
    rede.adicionar_produto(cafe)

    # Adiciona quantidades iniciais aos estoques.
    rede.registrar_entrada(matriz, arroz, 100)
    rede.registrar_entrada(matriz, feijao, 80)
    rede.registrar_entrada(matriz, cafe, 60)

    rede.registrar_entrada(filial1, arroz, 20)
    rede.registrar_entrada(filial2, feijao, 15)
