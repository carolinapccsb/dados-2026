paises = ["Brasil", "Estados Unidos", "China", "Chile", "Bolívia"]
print (paises)
pais = input("Insira o pais que será removido da lista: " )

for i in paises:
    if i.upper() == pais.upper():
        paises.remove(i)
        break
else:    
    print ("país nao encontrado")
print(paises)





#mesmo código só que resumido e usando o if em uma lista 

#paises = ["Brasil", "Estado Unidos", "China", "Chile", "Bolívia"]

#pais = input("Digite o país que deseja remover: ").lower()

#if pais in paises:
#    paises.remove(pais)

#print(paises)





#frutas = ["morango","tangerina","abacaxi","uva"]

#frutas = frutas + ["carambola"]
#frutas.append("laranja") #insere o elemento no final da lista
#frutas.insert(0, "banana") #insere o elemento na posição que vc indicar
#frutas.append(input("Digite uma fruta: ")) 
#frutas.remove ("uva")
#del frutas[1]
#frutas.pop() #remove o ultimo elemento da lista e qq inserção depois da lista
#print(frutas)

