altura = float(input("Digite a altura do reservatório (EM CENTÍMETROS): "))
largura = float(input("Digite a largura desse reservatório (EM CENTÍMETROS): "))
comprimento = float(input("Digite o comprimento do reservatório (EM CENTÍMETROS): "))
consumo = float(input("Quantos litros você consome por dia?: "))
volume = (altura*largura*comprimento)/1000
print(f"O volume é igual a {volume:.2f}")
autonomia = volume/consumo
if autonomia <2:
    print(f"Consumo elevado, sua autonomia é igual a {autonomia:.2f}")
elif autonomia >=2 and autonomia <=7:
    print (f"Consumo moderado, sua autonomia é igual a {autonomia:.2f}")
elif autonomia >7:
    print(f"Consumo reduzido, sua autonomia é igual a {autonomia:.2f}")
