produtos = []
quantidades = []

while True:
    try:
        produto = input("Digite o nome do produto: ").strip()
        if produto == "":
            raise ValueError("Preencha o nome do produto")

        quantidade = int(input("Digite a quantidade do produto: "))
        if quantidade > 1000 or quantidade < 0:
            raise ValueError("Preencha uma quantidade válida! ")

        produtos.append(produto)
        quantidades.append(quantidade)

    except ValueError:
        print("Erro")

    continuar = input("Deseja continuar (S/N): ").lower()
    if continuar != "s":
        break

for i in range(len(produtos)):
    print(f"produtos em estoque: {produtos[i]} | quantidade: {quantidades[i]}")
    
print(f"total do estoque: {sum(quantidades)}")

    
    

        
    
        
        



    




#quantidade negativa, >1000 e nome do produto vazio
#Exibir todos os produtos e suas respectivas quantidades.
#Calcular e exibir o total de produtos em estoque.
#Para sair do programa perguntar ao usuário se deseja cadastrar um novo produto

