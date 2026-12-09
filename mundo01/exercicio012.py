produto = float(input("Digite o valor do produto: "))
descont = (produto * 5) / 100
valor_final = produto - descont
print("Ficara com o desconto aplicado: {}".format(valor_final))
