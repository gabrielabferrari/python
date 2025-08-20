lista_de_compras = []

for i in range(10):
    nome = input("\nDigite o nome do produto: ")
    quantidade = float(input("Digite a quantidade de produtos: "))
    preco = float(input("Digite o preço do produto: R$"))
    
    lista_de_compras.append((nome, quantidade, preco))

total = 0

print("\nLista de Compras:")
for produto in lista_de_compras:
    nome, quantidade, preco = produto
    subtotal = quantidade * preco
    total += subtotal
    print(f"{nome} - Quantidade: {quantidade:2.0f} - Valor unitário: {preco:2.2f} - Subtotal: {subtotal:2.2f}")

print(f"\nTotal da compra: R${total:2.0f}")

precos = [prod[2] for prod in lista_de_compras]


menor_preco = min(precos)
maior_preco = max(precos)


for prod in lista_de_compras:
    if prod[2] == menor_preco:
        produto_mais_barato = prod
    if prod[2] == maior_preco:
        produto_mais_caro = prod

print(f"\nProduto mais barato: {produto_mais_barato[0]} - R${produto_mais_barato[2]:.2f}")
print(f"Produto mais caro: {produto_mais_caro[0]} - R${produto_mais_caro[2]:.2f}")

media_precos = sum(precos) / len(precos)
print(f"\nMédia dos preços: R${media_precos:.2f}")

produtos_abaixo_media = []
produtos_acima_ou_igual_media = []

for prod in lista_de_compras:
    if prod[2] < media_precos:
        produtos_abaixo_media.append(prod)
    else:
        produtos_acima_ou_igual_media.append(prod)


print("\nProdutos abaixo da média de preços:")
for prod in produtos_abaixo_media:
    print(f"{prod[0]} - R${prod[2]:.2f}")


print("\nProdutos com preços maiores ou iguais à média:")
for prod in produtos_acima_ou_igual_media:
    print(f"{prod[0]} - R${prod[2]:.2f}")