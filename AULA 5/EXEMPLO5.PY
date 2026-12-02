for i in range(0,12,2):
    
    print(i)
print("Fim de programa!")


numero= 1

while numero <= 10:
    if numero %2 ==0:
        print(numero)
    numero = numero + 1

numero_final = int(input("Digite o número: "))
numero_inicial = 2

while numero_inicial <= numero_final:
    if numero_inicial % 2 == 0:
        print(f"{numero_inicial} é par.")
    numero_inicial = numero_inicial + 1