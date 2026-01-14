## print de lei
print("Salve")

## Tipos de Dados:
print(10 + 5) ## Int
print(1.5 + 3.2) ## Float
print(True) ## Boolean
print(False) ## Boolean
print("Python") ##String

## Modo Interativo:
## Terminal -> 'Python'
## Sair do Modo Interativo:
## exit()

## Variaveis e Constantes
## Variaveis
nome = "Rafael"
idade =  20
nome, idade = "Rafa", 21
print(nome, idade)
# Constantes
BRAZILIAN_STATES = ["SP", "RJ", "MG"]
print(BRAZILIAN_STATES)

## Convertindo tipos:
print(int(1.02)) ## Retorna apenas o inteiro, independente de como vem formatado
print(int(1.02))
print(float(1.10)) ## Retorna apenas o float, independente de como vem formatado
print(float(100))

valor = 10
valor_str = str(valor)
print(type(valor)) ## Ver o tipo da variavel
print(type(valor_str))

print(100 / 2) #Retorna um float
print(5 // 2) # Retorna um inteiro

## INPUT
nome = input("Nome: ")
idade = input("Idade: ")

print(nome, idade)
print(nome, idade, end=" ...\n")
print(nome, idade, sep="#", end=" ...\n")
print(nome, idade, sep="#")
