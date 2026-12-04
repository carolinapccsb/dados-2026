palavra = input("Digite uma palavra:" ).lower()
vogais = 0

for i in palavra:
    if i in "aeiou":
        vogais = vogais+1

print(vogais)