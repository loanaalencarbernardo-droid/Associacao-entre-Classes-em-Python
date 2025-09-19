class Autor:
    def __init__(self, nome, nacionalidade):
        self.nome = nome
        self.nacionalidade = nacionalidade

    def __str__(self):
        return self.nome

class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

    def __str__(self):
        return f"{self.titulo} - {self.autor}"

# Criando autores
autor1 = Autor("George Orwell", "Britânico")
autor2 = Autor("Clarice Lispector", "Brasileira")

# Criando livros
livro1 = Livro("1984", autor1)
livro2 = Livro("A Hora da Estrela", autor2)
livro3 = Livro("Revolução dos Bichos", autor1)

# Exibindo resultados
print(livro1)
print(livro2)
print(livro3)
