class Jogador:
    def __init__(self, nome):
        self.nome = nome

    def __str__(self):
        return self.nome

class Time:
    def __init__(self, nome):
        self.nome = nome
        self.jogadores = []

    def adicionar_jogador(self, jogador):
        self.jogadores.append(jogador)

    def listar_jogadores(self):
        print(f"Jogadores do {self.nome}:")
        for j in self.jogadores:
            print(f"- {j}")

# Criando os times e jogadores
time1 = Time("Time A")
time2 = Time("Time B")

for nome in ["Jogador 1", "Jogador 2", "Jogador 3"]:
    time1.adicionar_jogador(Jogador(nome + " A"))
    time2.adicionar_jogador(Jogador(nome + " B"))

# Mostrar jogadores de cada time
time1.listar_jogadores()
print()
time2.listar_jogadores()
