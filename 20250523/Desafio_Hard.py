erro = 0
acerto = 0
n = int(input("Digite um número que queira fazer a tabuada: "))
for i in range(1,11):
    t = int(input(f"Quanto é {n}*{i}: " ))
    gabarito = n*i
    if t == gabarito:
        print("Certa resposta")
        acerto= acerto +1
    elif t != gabarito:
        print(f"Resposta errada, a resposta certa é {gabarito}")
        erro = erro +1
print(f"Quantidade de acertos: {acerto} ; Quantidade de erros: {erro}")
