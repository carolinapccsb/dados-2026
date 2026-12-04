frutas = ["morango","tangerina","abacaxi","uva"]

frutas = frutas + ["carambola"]
frutas.append("laranja") #insere o elemento no final da lista
frutas.insert(0, "banana") #insere o elemento na posição que vc indicar
frutas.append(input("Digite uma fruta: ")) 
frutas.remove ("uva")
del frutas[1]
frutas.pop() #remove o ultimo elemento da lista e qq inserção depois da lista
print(frutas)

