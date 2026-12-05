#peça o nome de uma pessoa e 4 notas e 0 a 10
#calcule a media e exiba o nome, a media com casa decimal e a situação
#a partir de 7, aprovado. entre 5 e 6,9 recuperação
#abaixo de 5 reprovado.


nome = input("Digite seu nome: ")
nota1 = float (input("Digite a primeira nota: "))
nota2 = float (input("Digite a segunda nota: "))
nota3 = float (input("Digite a terceira nota: "))
nota4 = float (input("Digite a quarta nota: "))

media = (nota1+nota2+nota3+nota4)/4
print(f"nome: {nome}")
print(f"Sua media final é: {media:.1f}")

if media <5:
    print("Status: Reprovada(o)")
elif media <7:
    print("Status: Em recuperação")
else: 
    print("Status: Aprovada(o)")







