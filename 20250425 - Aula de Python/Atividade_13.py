nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
if idade >= 70:
    print(f"{nome}, você tem direito a transporte público gratuito!")
else:
    print (f"{nome}, você ainda não tem 70 anos")