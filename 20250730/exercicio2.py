nome_arquivo = "nomes.txt"
novo_arquivo = "copia.txt"

for i in range(3):
    nome = input("Digite o nome: ")
    with open (nome_arquivo, "a") as arquivo:
        arquivo.write(f"{nome}\n")

with open(nome_arquivo, "r") as arquivo:
    linha = arquivo.readline()
    print(f"1: {linha}")
    linha = arquivo.readline()
    print(f"2: {linha}")
    linha = arquivo.readline()
    print(f"3: {linha}")

with open(nome_arquivo, "r") as arquivo:
    conteudo = arquivo.read()
with open(novo_arquivo, "w") as arquivo:
    arquivo.write(conteudo)