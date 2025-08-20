contatos = {}
while True:
    nome = input("Digite seu nome (digite 'fim' para encerrar): ")
    if nome == "fim":
        break
    else:
        media = float(input("Digite sua media: "))
        if media >= 7:
            sit = "APROVADO"
        elif media >= 5:
            sit = "RECUPERAÇÃO"
        elif media <5:
            sit = "REPROVADO"
        contatos[nome]= [media, sit]

for nome, (media, sit) in contatos.items():
    print(f"Nome: {nome} | Média: {media} | Situação: {sit}")

