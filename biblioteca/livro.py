class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def to_dict(self):
        return {
            "titulo": self.titulo,
            "autor": self.autor,
            "disponivel": self.disponivel
        }