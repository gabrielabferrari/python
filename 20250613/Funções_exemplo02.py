import math

# FUNÇÃO SOMA
def soma (n1, n2):
    soma = n1+n2
    return soma
# FUNÇÃO SUBTRAÇÃO
def subtracao (n1, n2):
    sub = n1-n2
    return sub

def multiplicacao (n1, n2):
    mut = n1*n2
    return mut

def divisao (n1, n2):
    div = n1/n2
    return div

def resto (n1, n2):
    res = n1%n2
    return res

def inte (n1, n2):
    inte = n1//n2
    return inte

def raizq (n1, n2):
    raizq = math.sqrt (n1 + n2)
    return raizq

def exp (n1, n2):
    exp = n1 ** n2
    return exp


# CODIGO PRINCIPAL
print('Bem vindo a calculadora')
num1 = int(input("Digite o primeiro numero: "))
num2 = int(input("Digite o segundo numero: "))
print("**MENU**")
print("1- Soma")
print("2- Subtração")
print("3- Multiplicação")
print("4- Divisão")
print("5- Resto de Divisão")
print("6- Valor inteiro da divisão")
print("7- Raiz quadrada")
print("8- Exponencial")
op = int(input('Digite o número do cálculo que deseja: '))
if op == 1:
    print(f"O valor de soma {num1} + {num2} = {soma(num1, num2)}")
elif op == 2:
    print(f"O valor da subtração {num1} + {num2} = {subtracao(num1, num2)}")
elif op == 3:
    print(f"O valor da multiplicação {num1} x {num2} = {multiplicacao(num1, num2)}")
elif op == 4:
    print(f"O valor da divisão {num1} / {num2} = {divisao(num1, num2)}")
elif op == 5:
    print(f"O valor do resto de divisão {num1} / {num2} = {resto(num1, num2)}")
elif op == 6:
    print(f"O valor do valor inteiro da divisão {num1} / {num2} = {inte(num1, num2)}")
elif op == 7:
    print(f"O valor da raiz quadrada de {num1} x {num2} = {raizq(num1, num2)}")
elif op == 8:
    print(f"O valor do exponencial {num1} ** {num2} = {exp(num1, num2)}")
   