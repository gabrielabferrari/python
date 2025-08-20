# FUNÇÃO RECEBENDO E RETORNANDO PARAMETRO
def nomeDaFuncao(parametro):
    print('Esta função recebeu ', parametro, 'como parâmetro. ')
    print('O tipo desse parâmetro, é: ', type(parametro))
    return "\nCurso de Python é top!"

# CÓDIGO PRINCIPAL
valor = "teste"
print(nomeDaFuncao(valor))