#NOME DO ARQUIVO
nome_do_arquivo = "20250730\exemplo.txt"

with open(nome_do_arquivo, "w") as arquivo:
#ESCREVENDO NO ARQUIVO
    arquivo.write("Hello, SESI\n")
    arquivo.write("Segundo linha de texto.\n")

#ADICIONAR
with open(nome_do_arquivo, "a") as arquivo:
    arquivo.write("Linha adicionada no fianl do arquivo.\n")

