
saldo = 0.0
extrato = []
numero_saques = 0
LIMITE_SAQUES = 3
LIMITE_VALOR_SAQUE = 500.0

while True:
    print("\n===== SISTEMA BANCÁRIO =====")
    print("[d] Depositar")
    print("[s] Sacar")
    print("[e] Exibir extrato")
    print("[q] Sair")

    opcao = input("Escolha uma opção: ").lower()

    if opcao == "d":
        try:
            valor = float(input("Valor do depósito: R$ ").replace(",", "."))
        except ValueError:
            print("Digite um valor válido.")
            continue

        if valor > 0:
            saldo += valor
            extrato.append(f"Depósito: R$ {valor:.2f}")
            print("Depósito realizado com sucesso!")
        else:
            print("O valor deve ser positivo.")

    elif opcao == "s":
        try:
            valor = float(input("Valor do saque: R$ ").replace(",", "."))
        except ValueError:
            print("Digite um valor válido.")
            continue

        if valor <= 0:
            print("Valor inválido.")
        elif valor > saldo:
            print("Saldo insuficiente.")
        elif valor > LIMITE_VALOR_SAQUE:
            print("Limite de R$ 500,00 por saque.")
        elif numero_saques >= LIMITE_SAQUES:
            print("Limite de 3 saques atingido.")
        else:
            saldo -= valor
            numero_saques += 1
            extrato.append(f"Saque: R$ {valor:.2f}")
            print("Saque realizado com sucesso!")

    elif opcao == "e":
        print("\n========== EXTRATO ==========")

        if extrato:
            for operacao in extrato:
                print(operacao)
        else:
            print("Nenhuma movimentação realizada.")

        print(f"\nSaldo atual: R$ {saldo:.2f}")
        print("=============================")

    elif opcao == "q":
        print("Obrigado por utilizar nosso banco!")
        break

    else:
        print("Opção inválida. Tente novamente.")
