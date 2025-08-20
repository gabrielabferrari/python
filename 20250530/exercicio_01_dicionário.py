palavras = {"vermelho": "red", "mesa": "table", "janela": "windows", "cadeira": "chair"}

print(f"Palvras para tradução: {palavras.keys()}")

print("**"*30)

while True:
    produto = input("Informe a palavra a ser pesquisado (escreva 'fim' para sair): ")
    if produto == 'fim':
        break
    if produto in palavras:
        print(f"A tradução é: {palavras [produto]}")
    else:
        print (f"O palavra não foi encontrada")
