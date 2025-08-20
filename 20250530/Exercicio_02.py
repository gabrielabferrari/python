lista = []
while True: 
    palav = input("Digite a palavra desejada (0 para sair): ")
    if palav == "0":
        break
    else:
        lista.append(palav)
print(lista)
pa = input("Digite a palavra para pesquisa: ")
qnt = lista.count(pa)
print(f"A palavra {pa}, aparece {qnt}x")
