numero = int(input("Digite um numero para vermos se ele e impar ou par: "))
numero = numero % 2
if numero == 0:
    print("O seu numero e par!")
else:
    print("Seu numero e impar!")
