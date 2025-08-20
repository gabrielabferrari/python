palavras = {}
palavra = input("Digite a palavra para ser contada: ")

for letra in palavra:
    if letra in palavras:
        palavras[letra]+=1
    else:
        palavras[letra]=1

print(palavras)



    
