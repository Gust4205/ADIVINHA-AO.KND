
import random

while True:
    print("1 - dificuldade 1")
    print("2 - dificuldade 2")
    print("3 - dificuldade 3")
    print("4 - dificuldade 4")
    print("5 - Sair")
    opcao = int(input("Digite a opção desejada (1 a 5): "))

    if opcao == 1:
        print("dificuldade 1")
        sorteio_max = 10
        tentativas_max = 5
    elif opcao == 2:
        print("dificuldade 2")
        sorteio_max = 20
        tentativas_max = 7
    elif opcao == 3:
        print("dificuldade 3")
        sorteio_max = 65
        tentativas_max = 15
    elif opcao == 4:
        print("dificuldade 4")
        sorteio_max = 100
        tentativas_max = 10
    elif opcao == 5:
        break
    else:
        print("Opção inválida, digite um número de 1 a 5")
        continue  # Continua para o início do loop

    # Configurações do jogo
    tentativas = 1
    errou = True
    numero = random.randint(0, sorteio_max)

    while tentativas <= tentativas_max:
        print("Tentativa:", tentativas)
        chute = int(input(f"Digite o seu chute (0 a { sorteio_max}): "))
        
        if chute == numero:
            print("Parabéns, você é o bonzão mesmo!")
            errou = False
            break
        else:
            print("Errou :c")
            if numero > chute:
                print("o numero sorteado é maior")
            else:
                print("o numero sorteado é menor")

        
        tentativas += 1
    
    if errou:
        print("O número sorteado era:", numero)  # mostra para quem errou
    print("### FIM DO JOGO ###")
