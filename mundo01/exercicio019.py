import random

n1 = str(input("Primeiro nome: "))
n2 = str(input("Segundo nome: "))
n3 = str(input("Terceiro nome: "))
n4 = str(input("Quarto nome: "))
ls = [n1,n2,n3,n4]
escolhido = random.choice(ls)
print(f"O sorteado foi:{escolhido}")
