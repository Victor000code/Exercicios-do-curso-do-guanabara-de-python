salario = float(input("Digite o seu salario para o aumento: "))

if salario > 1250.00:
    aumento = salario * 0.10
    aumento = aumento + salario
    print(f"O seu salario ficou: {aumento}")
else:
    aumento = salario * 0.10
    aumento = aumento + salario
    print(f"O salario ficou: {aumento}")
