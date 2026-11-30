nota1 = float (input ("Digite a primeira nota:"))
nota2 = float (input ("Digite a segunda nota:"))
nota3 = float (input("Digite a terceira nota:"))
media = (nota1 + nota2 + nota3)/3

print(f"media: {media:.1f}")

if media >=9.5:
    print ("Aprovado com mérito")
elif media >=7:
    print ("Aprovado")
elif media <=5:
    print ("Em recuperação")
else:
    print ("Reprovado")


match media:
    case media if media < 0 or media > 10:
        print("Nota inválida")
    case media if media >= 7.0:
        print("Aprovado")
    case media if media >= 5.0:
        print("Recuperação")
    case _:
        print("Reprovado")


    
   