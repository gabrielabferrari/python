while True:
    usuario = input("Digite o Usuário: ").lower()
    senha = input("Digite a senha: ").lower()
    if usuario == senha:
        print("Não foi possível, tente novamente")
    elif usuario != senha:
        print("Confirmado!")
        break 
    