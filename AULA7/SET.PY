numeros = [10,4,9,10,5,4,30,20,6,70,88,90,1,0,5]
nums = list(set(numeros))

print(nums)

#list = cria uma lista dentro de uma lista e a função set elimina os duplicados


cores = ["verde", "azul", "amarelo", "preto", "branco"]
cores.sort()
#modifica a ordem da lista
print (sorted(cores))
#mantem a lista e cria uma nova em ordem
print(cores)

#cores.sort()
#print(cores)
#print(sorted(cores))
#print (cores)

cores = ["Verde","Azul","Amarelo","Preto","Branco"]
cores2 = ["Rosa","Marrom","Cinza","Laranja"]
cores3 = cores

print(id(cores))
print(id(cores2))
print(id(cores3))


