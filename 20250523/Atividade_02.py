primos = ''
for numero in range(2, 100, 1):
    numero_primo = True
    for i in range (2, numero - 1, 1):
        if (numero % i )==0:
            numero_primo = False
            break
    if numero_primo:
        primos = primos + str(numero) + "; "
print(primos)  