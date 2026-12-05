#CRIAR UM ALGORITIMO QUE LEIA UMA IDADE
#E CASO O USUARIO DIGITE LETRA, IDADES NEGATIVAS E ACIMA 130

import traceback

try:
    idade = int(input("Digite sua idade: "))
    
    if idade < 0 or idade > 130:
         raise ValueError("idade deve ser entre 0 e 130")
    print("idade correta")
    print("continuando programa...")
except ValueError as erro:
    if "invalid literal for int()" in str(erro):
        print("voce digitou um caracter")
    else:
        print("Erro", erro)
    
    #traceback.print_exc()


