

def bhaskara (n1, n2, n3):
    delta = n2**2 - (4*n1*n3)
    if delta > 0:
        x1 = (-n2 + delta**0.5)/(2*n1)
        x2 = (-n2 - delta**0.5)/(2*n1)
        return x1, x2
    elif delta == 0:
        x = -n2/(2*n1)
        return x
    else: 
        return 'Não possui raízes reais'

def area (n1):
    area = n1*n1
    return area

def volume (n1):
    volume = n1**3
    return volume

print('Bem vindo a calculadora')
while True:
    print("")
    print("**MENU**")
    print("1- Calcular Bhaskara")
    print("2- Calcular Área do Quadrado")
    print("3- Calcular Volume do Cubo")
    print("4- Sair")
    op = int(input('Digite o número do cálculo que deseja: '))
    if op == 4:
        break
    elif op == 1:
        num1 = int(input("Digite o primeiro numero: "))
        num2 = int(input("Digite o segundo numero: "))
        num3 = int(input("Digite o segundo numero: "))
        print(f"O valor de bhaskara = {bhaskara(num1, num2, num3)}")
    elif op == 2:
        num1 = int(input("Digite o valor do lado do quadrado: "))
        print(f"O valor da area do quadrado de lado {num1} = {area(num1)}")
    elif op == 3:
        num1 = int(input("Digite o valor do lado do quadrado: "))
        print(f"O valor de {num1} x {num1} = {volume(num1)}")
    