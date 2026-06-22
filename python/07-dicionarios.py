pessoa = {
    "nome": "Ana",
    "idade": 30
}

print(pessoa)
print(pessoa["nome"])

#alterando valores
pessoa["idade"] = 31
print(pessoa)

#adicionando novo dado
pessoa["cidade"] = "São Paulo"
print(pessoa)

#removendo
del pessoa["idade"]
print(pessoa)

pessoaNova = {
    "Primeironome": "Vânia",
    "idade": 50
}

#ver chaves
print(pessoaNova.keys())

#ver valores
print(pessoaNova.values())

#ver chave e valor
print(pessoaNova.items())

#verificar se chave existe
print("nome" in pessoaNova)
print("Primeironome" in  pessoaNova)

#usar get
print(pessoaNova.get("Primeironome"))

#percorrer
for chave, valor in pessoaNova.items():
    print(chave, ":", valor)
