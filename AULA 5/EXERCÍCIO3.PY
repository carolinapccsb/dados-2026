
quantidade = 0
soma = 0

while True:
    numero = float (input("Digite um numero:"))
    soma= soma + numero
    quantidade = quantidade + 1
    condicao = input("Deseja continuar? S/s").strip()
    
    if condicao.lower() != "s":
          break

if quantidade >0:
    media = soma / quantidade
    print (f"soma {soma}")
    print (f"media {media:.2f}")
