

import traceback

try:
    temperatura = int(input("Digite a temperatura em graus celsius: "))
    
    if temperatura < -50 or temperatura > 60:
         raise ValueError("a temperatura deve ser entre -50 e 60")
    print("temperatura importada com sucesso")
    print("continuando programa...")
except ValueError as erro:
    if "invalid literal for int()" in str(erro):
        print("voce digitou um caracter")
    else:
        print("Erro", erro)
    