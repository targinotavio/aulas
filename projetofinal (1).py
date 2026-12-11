"""     
Discentes do projeto:
    Otávio Murilo Rocha Targino
    Talles Rafael Machado da Silva
    Vitor Arthur Lopes de Lucena
"""
# ===Primeira aula Cibergrid - Missão Resgate===

nome = input("Digite seu nome:")
vida = 100
pontuação = 100
energia = 100

#Status iniciais do jogador.

# ===Segunda aula Cibergrid - Missão Resgate===
print("-----Bem vindos ao jogo-----")


print(f"nome: {nome}")
print(f"vida: {vida}")
print(f"pontuação: {pontuação}")
print(f"energia: {energia}")
print("\n-----MENU-----")
print (" 1-Novo jogo")
print (" 2-Opção")
print (" 3-Sair")
opcao = int(input("Escolha sua opção:"))

# ===Terceira aula Cibergrid - Missão Resgate===

match opcao:
    case 1:
        if vida >= 80:
            print("jogo iniciado!")
        else:
            print(f"Vida insuficiente, jogo não iniciado (Vida atual: {vida}) (Mínimo: 80)")
    
    case 2:
        print("Opção")
    case 3:
        print("Sair")    
    case _ :
         print("Opção não encontrada!")

# ===Quarta aula Cibergrid - Missão Resgate===

#passo 1:
mapa = [
    ["P", ".", "D", ".", "F"],
        [".", "F", ".", "D", "."],
        [".", ".", ".", "F", "."],
        ["D", ".", "F", ".", "S"],
        [".", ".", ".", ".", "."],
    ]
#passo 2:
for i in range(len(mapa)):
    for j in range(len(mapa[i])):
        print(mapa[i][j], end=" ")
    j += 1
    print()
print()

# passo 3:
print("===Tabuleiro 5x5(Exibição alternativa com while)===")
i = 0
while i < len(mapa):
    j = 0
    while j < len(mapa[i]):
        print(mapa[i][j], end=" ")
        j += 1
    i += 1
    print()
#passo 4:
    linha_alvo = int(input("Digite a linha do alvo (0-4): "))
    coluna_alvo = int(input("Digite a coluna do alvo (0-4): "))
    mapa[linha_alvo][coluna_alvo] = "X"  # Marca o alvo com 'X'
    print("===Tabuleiro Atualizado com Alvo Marcado===")
    for i in range(len(mapa)):
        for j in range(len(mapa[i])):
            print(mapa[i][j], end=" ")
        print()




# Só pra lembrar, a matriz é representada da seguinte forma:
#Ponto final (.): para espaço livre.
#o Letra P: para o jogador.
#o Letra D: para pacote de dados.
#o Letra F: para firewall.
#o Letra S: para setor seguro.