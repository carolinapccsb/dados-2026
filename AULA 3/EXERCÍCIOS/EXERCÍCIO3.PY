numero1 = float (input("Digite um número:"))

numero2 = float (input("Digite outro número:"))

if numero2 > numero1:
    print (f"O número {numero2:g} é maior que o {numero1:g}")
elif numero1 > numero2:
    print (f"O número {numero1:g} é maior que o {numero2:g}")
else:
    print ("os numeros sao iguais")
