lista = [4, 5, 3, 5]
print(f"{lista} inicial {lista}")
lista.append(2)
print(f"Adiciona número 2 a {lista}")
lista.insert(2,-3)
print(f"Adiciona o -3 na posição 2 da lista {lista}")
lista.remove(4)
print(f"Remove o número 4 da lista {lista}")
lista.sort()
print(lista)
#Organiza a lista em ordem crescente
lista.reverse()
print(f"Inverte a lista {lista}")
qnt = lista.count(5)
print(qnt)
#conta quantos itens tem na lista
exc = lista.pop()
#tira o último número e usa como variável
print(lista)
print(exc)
del lista[2]
#del deleta o item que está na posição 2
print(lista)
del lista[2:5]
#deleta os itens de intervalo de 2 a 5 
print(lista)
lista.clear()
#apaga todos os itens 
print(lista)