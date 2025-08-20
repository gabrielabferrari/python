alunos = {}
media = 0
for i in range (3):
    nome = input("Digite o nome: ")
    p1 = float(input("Digite a nota da primeira prova: "))
    alunos[nome]=p1
    media = media + p1

media_turma = media/3
print(alunos)
print("**"*30)
for nome, p1 in alunos.items():
    print(f"O aluno {nome} tirou nota {p1}")
print(f"A média da turma é {media_turma:.2f}") 


    
