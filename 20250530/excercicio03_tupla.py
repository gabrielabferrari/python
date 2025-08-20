lista_fazer = []
lista_fazendo = []
lista_feito = []
while True:
    tarefa = input("Digite a tarefa: ")
    data = input("Digite a data: ")
    tarefad = tarefa + "," + data
    situacao = input("Digite a situação (FAZER, FAZENDO OU FEITO): ").lower()
    if situacao == "fazer":
        lista_fazer.append(tarefad)
    elif situacao == "fazendo":
        lista_fazendo.append(tarefad)
    elif situacao == "feito": 
        lista_feito.append(tarefad)
    sair = input("Enter para continuar ou 0 para sair: ")
    if sair == "0":
        break
print(lista_feito)
print(lista_fazendo)
print(lista_fazer)