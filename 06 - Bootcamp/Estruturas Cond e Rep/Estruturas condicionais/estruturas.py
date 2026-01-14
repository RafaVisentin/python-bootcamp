MAIOR_IDADE = 18
IDADE_PRE_MAIORIDADE = 17

idade = int(input("Informe sua idade:"))

if idade >= MAIOR_IDADE:
    print("Maior de idade.")
elif idade == IDADE_PRE_MAIORIDADE:
    print("Falta apenas 1 ano para a maioridade")
else:
    print("Menor de idade.") 
