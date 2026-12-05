x = 0
y = 0
branco = 0
nulo = 0
total = 0

while True:
    print("\n1 - Candidato X")
    print("2 - Candidato Y")
    print("3 - Branco")
    print("0 - Encerrar votação")

    voto = input("Digite seu voto: ")

    if voto == "0":
        break
    elif voto == "1":
        x += 1
    elif voto == "2":
        y += 1
    elif voto == "3":
        branco += 1
    else:
        nulo += 1

    total += 1

if total > 0:
    print(f"\nTotal de votos: {total}")
    print(f"Candidato X: {x} votos - {x/total*100:.2f}%")
    print(f"Candidato Y: {y} votos - {y/total*100:.2f}%")
    print(f"Brancos: {branco} votos - {branco/total*100:.2f}%")
    print(f"Nulos: {nulo} votos - {nulo/total*100:.2f}%")
else:
    print("Nenhum voto registrado.")