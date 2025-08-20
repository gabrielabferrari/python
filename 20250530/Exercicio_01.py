menor = 99999
maior = 0 
soma = 0 
multi = 1
lista = []
while True: 
    numeros = int(input("Digite um número inteiro (0 para sair): "))
    if numeros == 0:
        break
    lista.append(numeros)
    soma+=numeros
    multi*=numeros
    if menor>numeros:
        menor = numeros
    if maior<numeros:
        maior = numeros
print (lista)
print(f"A soma total dos números informados é {soma}")
print(f"A multipicação total dos números informados é {multi}")
print(f"O menor número lido é {menor}")
print(f"O maior número lido é {maior}")

