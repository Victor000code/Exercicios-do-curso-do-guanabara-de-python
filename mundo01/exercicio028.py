import random

nume_usuario = int(input("Digite um numero de 0 a 5 para tentar adivinhar o numero do computador: "))
computador = random.randint(0,5)
if computador == nume_usuario:
    print("Voce acertou o numero escolhido pelo o computador!!!")
else:
    print("Voce errou o numero!,tente novamente ")
