class Musica:
    def __init__(self, titulo, cantor):
        self.titulo = titulo
        self.cantor = cantor

    def __str__(self):
        return f"'{self.titulo}' - {self.cantor}"

class Playlist:
    def __init__(self, nome):
        self.nome = nome
        self.musicas = []

    def adicionar_musica(self, musica):
        self.musicas.append(musica)

    def listar_musicas(self):
        print(f"Playlist: {self.nome}")
        for musica in self.musicas:
            print(musica)

p = Playlist("Favoritas")
p.adicionar_musica(Musica("Imagine", "John Lennon"))
p.adicionar_musica(Musica("Hey Jude", "The Beatles"))
p.adicionar_musica(Musica("Bohemian Rhapsody", "Queen"))

p.listar_musicas()
