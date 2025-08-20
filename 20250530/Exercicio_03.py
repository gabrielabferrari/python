lista = []
lista_unicos = []
lista_repetidos = []
while True: 
    num = int(input("Digite um Número Inteiro (0 para sair): "))
    if num == 0:
        break
    else:
        if num in lista:
            lista_repetidos.append(num)
        else:
            lista_unicos.append(num)
    lista.append(num)
lista.sort()
lista_unicos.sort()
lista_repetidos.sort()
print(f"lista: {lista}")
print(f"lista unica: {lista_unicos}")
print(f"lista repetida: {lista_repetidos}")

