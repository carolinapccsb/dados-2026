senha = ""
tentativa=0
while senha != "123":
    senha = input("Digite a senha")
    if tentativa == 3:
        print("Acesso bloqueado!")
        break
print("Acesso permitido!")



senha_correta="123"
tentativa=0

while tentativa < 3:
    senha = input("Digite a senha:")
    
    if senha == senha_correta:
        print("Acesso permitido!")
        break
    else:
        tentativa = tentativa + 1
        print(f"Senha incorreta tentativas restantes {3-tentativa}")
else:
    print("Usuário bloqueado....")


    senha_correta="123"
tentativa=0

while tentativa < 3:
    senha = input("Digite a senha:")
    
    if senha == senha_correta:
        print("Acesso permitido!")
        break
    else:
        tentativa = tentativa + 1
        print(f"{"Sua última chance" if tentativa == 2 else "" } Senha incorreta tentativas restantes {3-tentativa}")
else:
    print("Usuário bloqueado....")