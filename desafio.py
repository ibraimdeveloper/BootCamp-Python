menu = """
============== menu ===============

(s) sacar
(d) depositar
(e) extrato
(q) sair

"""
saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3


while True:

    opcao = input(menu)

    if opcao == 'd':
        valor = float(input('informe o montante:'))
        if valor <= 0:
            print('Por favor forneca um montante valido.')
        else:
            saldo += valor
            extrato += f"Deposito R$ {valor:.2f}\n"
            print(f"Seu saldo atual e: {saldo}")


    elif opcao == 's':
        valor = float(input('informe o valor do saque:'))

        excedeu_saldo = valor > saldo
        excedeu_limite = valor > limite
        excedeu_saques = numero_saques >= LIMITE_SAQUES


        if excedeu_saldo:
            print('Saldo insuficiente. consulte a conta')
        elif excedeu_limite:
            print("Excedeu o limite de saque. consulte o seu limite de cada saque")
        elif excedeu_saques:
            print("Excedeu o numero de saques diarios")

        elif valor > 0:
            saldo -= valor
            extrato += f"saque: R$ {valor:.2f}\n"
            numero_saques +=1
        else:
            print("informe um valor de saque valido")



    elif opcao == 'e':
        print('=============== EXTRATO ==================')
        print("Nao foram realizadas movimentacoes." if not extrato else extrato)
        print(f"Saldo: R$ {saldo:.2f}")
        print("==========================================")


    elif opcao == 'q':
        break

    else:
        print('operacao invalida, por favor selecione novamente a operacao desejada')

