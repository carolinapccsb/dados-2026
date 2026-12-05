nome = input("Digite seu nome: ")
soma = 0

for i in range(4):
    nota = float(input(f"Digite a {i+1}ª nota: "))

    while nota < 0 or nota > 10:
        nota = float(input("Nota inválida. Digite novamente: "))

    soma = soma + nota

media = soma / 4

if media >= 7:
    situacao = "Aprovado"
elif media >= 5:
    situacao = "Em recuperação"
else:
    situacao = "Reprovado"

print(f"Nome: {nome}")
print(f"Média: {media:.1f}")
print(f"Situação: {situacao}")