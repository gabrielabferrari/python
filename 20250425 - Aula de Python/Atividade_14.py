nome = input("Digite o seu nome: ")
nota = float(input("Digite sua nota da prova: "))
if nota>=10:
    print("Sua nota esta Excelente!")
elif nota>=8:
    print("Sua nota está boa.")
elif nota >=7:
    print("Sua nota está Satisfatóra.")
elif nota >=5:
    print("Sua nota está ruim.")
elif nota <5:
    print("Sua nota está péssima.")