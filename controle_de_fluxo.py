#operadores de comparação
# == , => , =<, !=, <, >,

# print(10 == 10)
# print(10 != 10)
# print(10 > 11)
# print(10 < 11)
# print(10 <= 15)
# print(10 >= 15)
# print("IndiO" == "Indio")
# print("10" == "dez")

#Condicionais
#if else elif
# print(bool(1))

# if 10 != 10 :
#     print("Entrou no if.") #identação

# elif 10 == 10 :
#     print("Entrou no elif!")

# else:
#     print("Entre no else.")

#cinema e o filme é para 18 anos
#se tiver 18 anos, pode entrar
#se não tiver 18 anos, somente com acompanhante
# Não pode entrar.
#idade = 17
idade = int(input("Qual sua idade ? "))
acompanhante = True

if idade >= 18 :
    print("Liberado sem acompanhante")
    
elif idade <= 18 :
    if acompanhante == True:
        print("Somente com acompanhante!")
    
else:
    print("Não pode entrar!")

comida = "manga"

if comida == "arroz":
    print("Você escolheu arroz")
elif comida == "maçã":
    print("Você escolheu maçã")
elif comida == "manga":
    print("Você escolheu manga")
