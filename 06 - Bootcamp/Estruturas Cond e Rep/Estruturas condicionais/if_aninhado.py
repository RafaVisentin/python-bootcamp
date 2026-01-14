conta_normal = True
conta_universitaria = False

saldo = 2000
saque = 2000
cheque_especial = 450

if conta_normal:
    if saldo >= saque:
        print("Saque realizado com sucesso!")
    elif saque >= (saldo + cheque_especial):
        print("Saque realizado com uso do cheque especial")
    else:
        print("Não foi possível realizar o saque \nSaldo insuficiente")
elif conta_universitaria:
    if saldo >= saque:
        print("Saque realizado com sucesso")
    else:
        print("Sem saldo.")
else:
    print("Sistema não reconheu o tipo de conta. \nEntre em contato com a Agência.")
