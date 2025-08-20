pessoas = {}
pessoas_maior = {}
while True:
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    pessoas[nome]=idade
    sair = input("Digite 'fim' se deseja sair, ou enter para continuar: ")
    if sair == "fim":
        break
    else: 
        print(pessoas)
print(pessoas)
for nome, idade in pessoas.items():
    if idade >= 18:
        pessoas_maior[nome]=idade
print(pessoas_maior)
print(f"As pessoas maiores de idade são: {pessoas_maior}")



        


    
