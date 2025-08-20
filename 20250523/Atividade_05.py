soma_mulheres = 0
soma_homens = 0
soma_total = 0
idade_total = 0
idade_homens = 0
idade_mulheres= 0
for contagem in range (4):
 sexo = input("Escreva seu sexo 'F' para Feminio e 'M' para Masculino: ").lower()
 idade = int(input("Digite sua idade: "))
if sexo == "m":
  soma_homens = soma_homens + 1
  idade_homens = idade + idade_homens
elif sexo == "f":
   soma_mulheres = soma_mulheres + 1
   idade_mulheres = idade + idade_mulheres
soma_total = soma_homens + soma_mulheres
idade_total = idade_homens + idade_mulheres
print(f"A idade média das Mulheres é igual a: {idade_mulheres/soma_mulheres:.2f}")
print(f"A idade média dos Homens é igual a {idade_homens/soma_homens:.2f}")
print(f"Idade média total é igual a: {idade_total/soma_total:.2f}")
  