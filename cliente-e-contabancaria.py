class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf

    def __str__(self):
        return self.nome

class ContaBancaria:
    def __init__(self, numero, cliente):
        self.numero = numero
        self.cliente = cliente

    def mostrar_dados(self):
        return f"Titular: {self.cliente} - Número da Conta: {self.numero}"

cliente1 = Cliente("Ana Silva", "123.456.789-00")
cliente2 = Cliente("João Pereira", "987.654.321-99")

conta1 = ContaBancaria("00012345-6", cliente1)
conta2 = ContaBancaria("00098765-4", cliente2)

print(conta1.mostrar_dados())
print(conta2.mostrar_dados())
