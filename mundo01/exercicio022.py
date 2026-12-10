nome = str(input("Digite o seu nome: ")).strip()
primeiro_nome = nome.split()[0]

print("Analisando o seu nome....")
print(f"Seu nome em letras mmaiusculas: {nome.upper()}")
print(f"O seu nome com letras minusculas: {nome.lower()}")
print(f"Seu nome tem ao todo {len(nome) - nome.count(' ')} letras")
print(f"Seu primeiro nome:{primeiro_nome}, e ele tem {len(primeiro_nome)} letras")
