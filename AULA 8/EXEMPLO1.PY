try:
    numero = int(input('Digite um número:'))
    print(60/numero)
    print("Continuação de programa...")
except:
    print('Não é possível dividir número por zero!')
print("Fim de programa!")


try:
    numero = int(input('Digite um número:'))
    print(60/numero)
    print("Continuação de programa...")
except ZeroDivisionError:
    print('Não é possível dividir número por zero!')
except ValueError:
    print("Caracteres inválidos na entrada de dados!")
print("Fim de programa!")