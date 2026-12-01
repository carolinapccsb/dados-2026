idade = 16
possui_habilitacao = True

if idade >= 18 and possui_habilitacao:
    print("Pode dirigir")
else: 
    print("Não pode dirigir")


#TERNARIO 
print("Pode dirigir" if idade >= 18 and possui_habilitacao else "Não pode dirigir")