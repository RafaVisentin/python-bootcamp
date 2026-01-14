#Exemplos
saldo = 1000
saque = 200
limite = 100

saldo >= saque #true
saque <= limite #false

#Operador E (and)
saldo = 1000
saque = 200
limite = 100

saldo >= saque and saque <= limite #Precisa tudo ser verdadeiro para retornar true.
#false
saldo >= saque and saque <= limite #Apenas uma expressão retornar true é true, precisa que tudo seja false para retornar false
#true

#Operador Negação
contatos_emergencia = []

not 1000 > 1500
#True
not contatos_emergencia
#True
not "saque 1500;"
#false
not ""
#true

#Parênteses
saldo = 1000
saque = 200
limite = 100
conta_especial = True

saldo >= saque and saque <= limite or conta_especial and saldo >= saque
#true
(saldo >= saque and saque <= limite) or (conta_especial and saldo >= saque)
#true -- Melhor leitura