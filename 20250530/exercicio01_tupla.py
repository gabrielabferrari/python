lista_nomes = []
lista_nota1 = []
lista_nota2 = []
lista_media = []
lista_situacao = []
media_p1 = 0
media_p2 = 0

for i in range(3):
    nome = input("Digite seu nome: ")
    nota1 = float(input("Digite a nota da sua primeira prova: "))
    nota2 = float(input("Digite a nota da sua segunda prova: "))
    lista_nomes.append(nome)
    lista_nota1.append(nota1)
    lista_nota2.append(nota2)

for i in range(3): 
    media1 = (lista_nota1[i]+lista_nota2[i])/2
    lista_media.append(media1)
    if media1 >= 7:
        sit = "APROVADO"
        print(f"{nome}, está APROVADO! {media1}")
    else:
        sit= "REPROVADO"
        print(f"{nome}, está REPROVADO! {media1}")
    lista_situacao.append(sit)

for i in range(3):
    media_p1 += lista_nota1[i]
    media_p2 += lista_nota2[i]
media_p1 = media_p1/3
media_p2 = media_p2/3

print(f"Nomes dos alunos: {lista_nomes}")
print(f"Notas 1:          {lista_nota1}")
print(f"Notas 2:          {lista_nota2}")
print(f"Médias dos alunos:{lista_media}")
print(f"Médias nota 1:    {media_p1:.2f}")
print(f"Médias nota 2:    {media_p2:.2f}")
print(f"Situações:        {lista_situacao}")



    
        
