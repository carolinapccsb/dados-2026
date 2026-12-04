#Faça um programa que receba a temperatura média de cada mês do ano e armazene-as em uma lista.
#Em seguida, calcule a média anual das temperaturas e mostre a média calculada juntamente com todas
#as temperaturas acima da média anual, e em que mês elas ocorreram (mostrar o mês por extenso: 1 – Janeiro, 2 – Fevereiro,

temperaturas = []
meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
soma = 0

for mes in meses:
    temp = float(input(f"Digite a temperatura media de {mes}" ))
    temperaturas.append(temp)
    soma+=temp
    
media=soma/len(temperaturas)
print(f"a media anual é {media:.1f}:")
for i in range(len(temperaturas)):
    if temperaturas[i] > media:

        print((f"media {meses[i]} de {temperaturas[i]} superior a media anual"))


