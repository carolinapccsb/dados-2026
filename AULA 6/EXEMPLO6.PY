frutas = ["morango","tangerina","abacaxi","uva"]


#len retorna ao tamanho da lista, quantos elementos tem na lista

for i in range(len(frutas)):
    print(i, frutas[i])


#usando o enumerate
for indice, fruta in enumerate(frutas):
    print(indice, fruta)
    