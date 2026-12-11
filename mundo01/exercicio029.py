velocidade = int(input("Qual era sua velocidade?: "))
if velocidade >80:
    print("Voce esta multado!!! ")
    pagar = velocidade - 80
    pagar = pagar * 7.00
    print(f"Voce tera que pagar uma multa de {pagar} reais! ")
else:
    print("Voce esta na velocidade correta! ")
