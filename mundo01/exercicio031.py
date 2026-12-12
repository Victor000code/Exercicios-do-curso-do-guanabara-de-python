distancia = int(input("Qual e a distancia da viagem?: "))
if distancia <= 200:
    v1 = distancia - 200
    v2 = v1 + 200
    total_viagem = v2 * 0.50
    print(f"A viagem custou: {total_viagem} ")
else:
    v1 = distancia - 200
    v2 = v1 + 200
    total_viagem = v2 * 0.45
    print(f"A viagem ficou: {total_viagem} ")

