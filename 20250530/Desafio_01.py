lista = []
lista_pares = []
lista_impares = []
soma = 0
while True:
    num = int(input("Digite os números inteiros (0 para sair): "))
    if num == 0:
        break
    else:
       lista.append(num) 
    print(lista)
    soma += num
for i in (lista): 
    if i % 2 == 0: 
        lista_pares.append(i)
    else:
        lista_impares.append(i)
lista_pares.sort()
lista_impares.sort()
lista.sort()
print(lista)
print(f"Números pares: {lista_pares}")
print(f"Números ímpares: {lista_impares}")
print(soma)