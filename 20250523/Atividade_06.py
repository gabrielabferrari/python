sequencia = ''
for numero in range(5, 100, 1):
 if (numero % 7 )==0:
  if (numero % 5)!=0: 
   sequencia = sequencia + str(numero) + "; " 
print(sequencia)