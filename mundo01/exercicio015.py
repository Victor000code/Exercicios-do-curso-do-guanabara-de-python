Dias = int(input("Quantos dias alugados?: "))
Km = float(input("Quantos km rodados?: "))
pago = (Dias * 60) + (Km * 0.15 )
print("Total a pagar ficaria: {:.2f}".format(pago))
