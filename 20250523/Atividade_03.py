quant = 0
soma = 0
menor = 999999999
maior = 0
for contador in range (10):
    numero = int(input(f"Digite valores inteiros {contador}: "))
    if menor>numero:
        menor = numero
    soma = numero + soma
    quant = quant + 1
    if maior<numero:
        maior = numero
print(f"A média dos números lidos é {soma/quant}")
print(f"O menor número lido é {menor}")
print(f"O maior número é {maior}")


