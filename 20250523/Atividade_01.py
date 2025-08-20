letra = input("Digite uma letra (vogal, consoante ou símbolo): ")
letra = letra.lower()
if letra in "aeiou":
    print(f"O caracter é uma Vogal, {letra}")
elif letra in "bcdfghjklmnpqrstvwxyz":
    print(f"O caracter é uma consoante, {letra}")
else:
    print(f"O caracter digitado é um símbolo, {letra}")
