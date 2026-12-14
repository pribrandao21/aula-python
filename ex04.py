nome = str(input("Qual é o seu nome ? "))
idade = int(input("Qual é o sua idade ? "))
altura = float(input("Qual é a sua altura? "))
cidade = str(input("Qual é a sua cidade ? "))
esta_trabalhando = bool(input("Você está trabalhando ? 1 para sim e 0 para não "))


print(f"\nNome: {nome} {type(nome)}")
print(f"Idade: {idade} {type(idade)}")
print(f"Altura: {altura} {type(altura)}")
print(f"Cidade: {cidade} {type(cidade)}")
print(f"Trabalhando: {esta_trabalhando} {type(esta_trabalhando)}")
