import random

lista = []
sort = []
lista_nova = []
while True: 
    nome = input("Digite o seu nome (0 para sair): ")
    if nome == "0":
        break
    lista.append(nome)
print(f"Lista: {lista}")


for i in (lista): 
    sort = random.choice(lista)
    print(f"Nome sorteado: {sort}")
    lista_nova.append(sort)
    lista.remove(sort)
print(f"lista: {lista}")
lista_nova.sort()
print(f"nova lista:{lista_nova}")
lista.sort()
print(f"Lista em ordem: {lista}")
