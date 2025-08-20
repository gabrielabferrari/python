import string

def validar_senha(senha):
    if len(senha) < 8:
        return False
    maiuscula = False
    minuscula = False
    numero = False
    especial = False
    for i in senha:
        if i.isupper():
            maiuscula = True
        elif i.islower():
            minuscula = True
        elif i.isdigit():
            numero = True
        elif i in string.punctuation:
            especial = True
    if (maiuscula and minuscula and numero and especial) == True:
        return True

while True:
    print ("Mínimo 8 caracteres. Deve conter pelo menos 1 letra maiúscula, 1 minúscula, 1 número e 1 caractere especial")
    senha = input("Digite uma senha forte: ")
    if validar_senha(senha) == True:
        print("Senha válida!")
        break
    else:
        print("Senha Inválida! Tente novamente.")
    