
from abc import ABC, abstractmethod
from datetime import datetime


class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf
        self.contas = []

    def adicionar_conta(self, conta):
        self.contas.append(conta)


class Conta:
    def __init__(self, numero, cliente):
        self.agencia = "0001"
        self.numero = numero
        self.cliente = cliente
        self.saldo = 0.0
        self.historico = []

    def depositar(self, valor):
        if valor <= 0:
            print("Valor de depósito inválido.")
            return False

        self.saldo += valor
        return True

    def sacar(self, valor):
        if valor <= 0 or valor > self.saldo:
            print("Valor inválido ou saldo insuficiente.")
            return False

        self.saldo -= valor
        return True

    def registrar(self, transacao):
        if transacao.executar(self):
            self.historico.append(
                (datetime.now(), transacao)
            )
            print("Operação realizada com sucesso!")

    def exibir_extrato(self):
        print("\n======= EXTRATO =======")

        if not self.historico:
            print("Nenhuma movimentação realizada.")

        for data, transacao in self.historico:
            print(
                f"{data:%d/%m/%Y %H:%M} | "
                f"{transacao.tipo}: "
                f"R$ {transacao.valor:.2f}"
            )

        print(f"Saldo: R$ {self.saldo:.2f}")


class ContaCorrente(Conta):
    def __init__(
        self, numero, cliente,
        limite=500.0, limite_saques=3
    ):
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques

    def sacar(self, valor):
        hoje = datetime.now().date()

        saques_hoje = sum(
            1 for data, transacao in self.historico
            if isinstance(transacao, Saque)
            and data.date() == hoje
        )

        if valor > self.limite:
            print("Limite por saque excedido.")
            return False

        if saques_hoje >= self.limite_saques:
            print("Limite diário de saques atingido.")
            return False

        return super().sacar(valor)


class Transacao(ABC):
    def __init__(self, valor):
        self.valor = valor

    @property
    @abstractmethod
    def tipo(self):
        pass

    @abstractmethod
    def executar(self, conta):
        pass


class Deposito(Transacao):
    @property
    def tipo(self):
        return "Depósito"

    def executar(self, conta):
        return conta.depositar(self.valor)


class Saque(Transacao):
    @property
    def tipo(self):
        return "Saque"

    def executar(self, conta):
        return conta.sacar(self.valor)


def encontrar_cliente(clientes, cpf):
    return next(
        (cliente for cliente in clientes
         if cliente.cpf == cpf),
        None
    )


def escolher_conta(clientes):
    cpf = input("CPF do titular: ").strip()
    cliente = encontrar_cliente(clientes, cpf)

    if not cliente or not cliente.contas:
        print("Cliente ou conta não encontrado.")
        return None

    for conta in cliente.contas:
        print(
            f"Conta {conta.numero} - "
            f"Agência {conta.agencia}"
        )

    try:
        numero = int(input("Número da conta: "))
    except ValueError:
        print("Número inválido.")
        return None

    return next(
        (conta for conta in cliente.contas
         if conta.numero == numero),
        None
    )


def main():
    clientes = []
    contas = []

    while True:
        print("\n===== SISTEMA BANCÁRIO POO =====")
        print("[d] Depositar")
        print("[s] Sacar")
        print("[e] Extrato")
        print("[nu] Novo usuário")
        print("[nc] Nova conta")
        print("[lc] Listar contas")
        print("[q] Sair")

        opcao = input("Opção: ").lower().strip()

        if opcao == "nu":
            cpf = input("CPF: ").strip()

            if encontrar_cliente(clientes, cpf):
                print("CPF já cadastrado.")
            elif not cpf:
                print("CPF inválido.")
            else:
                nome = input("Nome completo: ").strip()
                clientes.append(Cliente(nome, cpf))
                print("Usuário cadastrado!")

        elif opcao == "nc":
            cpf = input("CPF do titular: ").strip()
            cliente = encontrar_cliente(clientes, cpf)

            if not cliente:
                print("Cadastre o usuário primeiro.")
            else:
                conta = ContaCorrente(
                    len(contas) + 1, cliente
                )
                contas.append(conta)
                cliente.adicionar_conta(conta)
                print(f"Conta {conta.numero} criada!")

        elif opcao == "lc":
            if not contas:
                print("Nenhuma conta cadastrada.")

            for conta in contas:
                print(
                    f"Agência {conta.agencia} | "
                    f"Conta {conta.numero} | "
                    f"{conta.cliente.nome}"
                )

        elif opcao in ("d", "s", "e"):
            conta = escolher_conta(clientes)

            if conta is None:
                continue

            if opcao == "e":
                conta.exibir_extrato()
            else:
                try:
                    valor = float(
                        input("Valor: R$ ").replace(",", ".")
                    )
                except ValueError:
                    print("Digite um valor numérico.")
                    continue

                if opcao == "d":
                    transacao = Deposito(valor)
                else:
                    transacao = Saque(valor)

                conta.registrar(transacao)

        elif opcao == "q":
            print("Até logo!")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
