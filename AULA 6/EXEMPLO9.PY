lista = [10,40,20,30]
soma = 0
menor = 0
maior = 99999
#Escreva um programa que calcule a soma de todos os elementos de uma lista.

for i in lista:
    soma= soma + i
    if i > maior:
        maior = i
    if i < menor:
        menor = i    
print (f"soma da lista: {soma}")

print(f"maior valor: {maior}")
print(f"menor valor: {menor}")