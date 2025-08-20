lista_todos = []
lista_par = []
lista_impar = []

def verifica_par_impar(i):
        if i % 2 == 0:
            lista_par.append(i)
            return lista_par
        else: 
            lista_impar.append(i)
            return lista_impar

while True:
    num = int(input("Digite um número inteiro (-1 para sair): "))
    if num == -1:
        break
    else:
        verifica_par_impar(num)
        lista_todos.append(num)

lista_todos.sort()
lista_todos.reverse()
lista_par.sort()
lista_impar.sort()
print(f"A lista de todos os números em ordem decrescente é {lista_todos}")
print(f"A lista de todos os números pares em ordem crescente é {lista_par}")
print(f"A lista de todos os números impares em ordem crescente é {lista_impar}")



