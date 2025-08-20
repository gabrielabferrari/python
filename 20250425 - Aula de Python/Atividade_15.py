idade = int(input("Digite sua idade: "))
if idade >=18:
    cnh = input("Você tem carteira de motorista? Responda com 'sim' ou 'não': ")
    if cnh == "sim":
        carro = input("Você tem um carro? Responda com 'sim' ou 'não': ")
        if carro =="sim":
            print("Pode dirigir")
        else:
            print("Você precisa de um veículo")
    else: 
        print ("Você não pode dirigir, precisa de uma CNH")
else:
    print ("Você é muito jovem")
    

