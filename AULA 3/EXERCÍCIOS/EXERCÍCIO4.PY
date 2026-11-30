numero1 = float(input("Digite um número:"))
numero2 = float(input("Digite outro número:"))
operacao = input("Digite +, -, / ou *")
match operacao:
    case "+":
        resultado = numero1 + numero2
    case "-":
        resultado = numero1 - numero2
    case "*":    
        resultado = numero1 * numero2
    case "/":    
        if numero2 !=0:
            resultado = numero1 / numero2 
        else:    
            print("Indefinido")    
            exit ()
    case _: 
        print ("Operação inválida")  
        exit ()      
print (f"O resultado é: {resultado:g}")
