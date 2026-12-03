
def depositar(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print("Depósito realizado com sucesso!")
    else:
        print("Valor de depósito inválido.")

    return saldo, extrato


def sacar(*, saldo, valor, extrato, limite,
          numero_saques, limite_saques):

    if valor <= 0:
        print("Valor inválido.")
    elif valor > saldo:
        print("Saldo insuficiente.")
    elif valor > limite:
        print("O saque excede o limite de R$ 500.")
    elif numero_saques >= limite_saques:
        print("Limite diário de saques atingido.")
    else:
        saldo -= valor
        numero_saques += 1
        extrato += f"Saque: R$ {valor:.2f}\n"
        print("Saque realizado com sucesso!")

    return saldo, extrato, numero_saques


def exibir_extrato(saldo, /, *, extrato):
    print("\n========== EXTRATO ==========")
    print(extrato if extrato else "Nenhuma movimentação.")
    print(f"Saldo atual: R$ {saldo:.2f}")
    print("=============================")


def criar_usuario(usuarios):
    cpf = input("CPF (somente números): ").strip()

    if any(u["cpf"] == cpf for u in usuarios):
        print("CPF já cadastrado!")
        return

    nome = input("Nome completo: ")
    nascimento = input("Data de nascimento: ")
    endereco = input("Endereço: ")

    usuarios.append({
        "nome": nome,
        "cpf": cpf,
        "nascimento": nascimento,
        "endereco": endereco
    })

    print("Usuário cadastrado com sucesso!")


def criar_conta(agencia, numero, usuarios):
    cpf = input("CPF do titular: ").strip()

    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            print("Conta criada com sucesso!")
            return {
                "agencia": agencia,
                "numero": numero,
                "usuario": usuario
            }

    print("Usuário não encontrado.")
    return None


def listar_contas(contas):
    if not contas:
        print("Nenhuma conta cadastrada.")
        return

    for conta in contas:
        print(f"\nAgência: {conta['agencia']}")
        print(f"Conta: {conta['numero']}")
        print(f"Titular: {conta['usuario']['nome']}")


def main():
    saldo = 0.0
    extrato = ""
    limite = 500.0
    numero_saques = 0
    limite_saques = 3
    usuarios = []
    contas = []
    agencia = "0001"

    while True:
        print("\n===== SISTEMA BANCÁRIO V2 =====")
        print("[d] Depositar")
        print("[s] Sacar")
        print("[e] Extrato")
        print("[nu] Novo usuário")
        print("[nc] Nova conta")
        print("[lc] Listar contas")
        print("[q] Sair")

        opcao = input("Escolha uma opção: ").lower()

        if opcao in ("d", "s"):
            try:
                valor = float(
                    input("Informe o valor: R$ ").replace(",", ".")
                )
            except ValueError:
                print("Digite um número válido.")
                continue

            if opcao == "d":
                saldo, extrato = depositar(
                    saldo, valor, extrato
                )
            else:
                saldo, extrato, numero_saques = sacar(
                    saldo=saldo,
                    valor=valor,
                    extrato=extrato,
                    limite=limite,
                    numero_saques=numero_saques,
                    limite_saques=limite_saques
                )

        elif opcao == "e":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "nu":
            criar_usuario(usuarios)

        elif opcao == "nc":
            conta = criar_conta(
                agencia, len(contas) + 1, usuarios
            )
            if conta:
                contas.append(conta)

        elif opcao == "lc":
            listar_contas(contas)

        elif opcao == "q":
            print("Obrigado por utilizar nosso banco!")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()
