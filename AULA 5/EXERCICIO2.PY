quantidade = int (input("Quantas pessoas gostaria de cadastrar: "))
pessoamenor = 0
pessoamaior = 0

for i in range(quantidade):
    idade = int (input(f"Digite sua idade {i+1}: "))

    if idade >=18:
        pessoamaior = pessoamaior+1
    else:
        pessoamenor = pessoamenor+1

print(f"São maiores de idade {pessoamaior}")
print(f"São menores de idade {pessoamenor}")
