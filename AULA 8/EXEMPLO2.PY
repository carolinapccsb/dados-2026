try:
    numeros = [10,40,19]
    print(numeros[3])
    print("Continuação do programa...")
except IndexError:
    print("Tentativa de acesso a um indice fora da faixa do vetor")
finally:
    print("Fecha os arquivos, encerrar conexao com o banco de dados")
print("Fim de programa")
