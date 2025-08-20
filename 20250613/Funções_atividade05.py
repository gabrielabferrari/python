def função_aplicar_desconto(preco, percentual):
    desconto = (percentual/100)*preco
    função_aplicar_desconto = preco - desconto
    return função_aplicar_desconto

preco = float(input("Digite o preço do produto: "))
percentual = int(input("Qual o percentual de desconto para o preço do produto digitado?: "))
if percentual <= 0:
    print (f"Percentual inválido! Como não houve desconto, o valor a ser pago pelo produto é R$ {preco}")
else:
    print(f"O valor final do produto a ser pago é R$ {função_aplicar_desconto(preco, percentual)}")
