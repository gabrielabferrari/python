frutas = {}
preco = 0
nome = ""
for i in range(3):
    nome = input("Digite o nome da fruta: ")
    preco = float(input("Digite o preço desse produto: "))
    frutas[nome]=preco
    print(F"Preço por quilo: {frutas}")    
