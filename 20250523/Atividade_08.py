fatorial = 1
n = int(input("Digite um número para descobrir o fatorial: "))
for i in range(n):
    fatorial = fatorial*(i+1)
print(f"O fatorial de {n} é {fatorial}")
