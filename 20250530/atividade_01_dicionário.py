contatos = {}
while True:
    nome = input("Digite seu nome (digite 'fim' para encerrar): ")
    if nome == "fim":
        break
    else:
        numero = input("Digite o número do seu telefone: ")
        email = input("Digite seu email: ")
        contatos[nome]= [numero, email]

for nome, (numero, email) in contatos.items():
    print(f"Nome: {nome} | Telefone: {numero} | E-mail: {email}")

