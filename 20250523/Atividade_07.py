resultado = ''
palavra = input("Digite uma plavra: ")
for i in range(len(palavra) - 1, -1, -1):
   resultado += palavra[i]
print(f"A palavra {palavra} invertida é {resultado}")