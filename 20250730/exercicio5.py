nome_arquivo = "arquivo.txt"

while True:
    nome = input("Digite o seu nome: ")
    nota = int(input("Dgite sua nota: "))
    sair = input("Digite enter para continuar ou 's' para Sair: " ).lower()
    if sair == "s":
        break
    with open (nome_arquivo, "a") as arquivo:
        arquivo.write(f"{nome} = {nota}\n")

with open(nome_arquivo, "r") as arquivo:
    linha = arquivo.readline()
    print(f": {linha}")
