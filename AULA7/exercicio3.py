#Ler uma lista de 10 números e mostre-os na ordem invertida.

numeros = []


for numero in range(10):

    nums = int(input("Digite uma sequencia de numeros:" ))
    numeros.append(nums)

print(numeros[::-1])
