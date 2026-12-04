#Ler uma lista com 4 notas, em seguida o programa deve exibir as notas e a média.

notas = []
soma = 0

for i in range (4):
    nota = float(input("Digite a nota:" ))
    notas.append(nota)
    soma += nota
media = soma/len(notas)
print(soma)
print(notas)
print(media)
