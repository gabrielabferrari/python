lista_medias = []
def dicionario(lista_medias):
    dicionario_medias = {"APROVADO":0, 
    "REPROVADO":0, 
    "RECUPERAÇÃO":0}
    for media in lista_medias:
        if media >= 7:
            dicionario_medias["APROVADO"]+=1
        elif media >=5:
            dicionario_medias["RECUPERAÇÃO"]+=1
        elif media <5:
            dicionario_medias["REPROVADO"]+=1
    return dicionario_medias

while True:
    media = float(input("Digite a média do aluno (-1 para sair): "))
    if media == -1:
        break
    else:
       lista_medias.append(media)
       dicionario(lista_medias)
print(f"A quantidade de alunos com as situações Aprovado, Recuperação e Reprovado é {dicionario(lista_medias)}")