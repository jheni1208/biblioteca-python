import json
import os
from livro import Livro


class Biblioteca:

    def __init__(self):
        self.livros = []
        self.carregar()

    def cadastrar(self):
        titulo = input("Título: ")
        autor = input("Autor: ")

        livro = Livro(titulo, autor)
        self.livros.append(livro)

        self.salvar()

        print("Livro cadastrado!\n")

    def listar(self):

        if not self.livros:
            print("Nenhum livro cadastrado.\n")
            return

        for i, livro in enumerate(self.livros, start=1):

            status = "Disponível"

            if not livro.disponivel:
                status = "Emprestado"

            print(f"{i}. {livro.titulo} - {livro.autor} ({status})")

        print()

    def emprestar(self):

        self.listar()

        if not self.livros:
            return

        indice = int(input("Número do livro: ")) - 1

        if self.livros[indice].disponivel:
            self.livros[indice].disponivel = False
            print("Livro emprestado!\n")
        else:
            print("Livro já está emprestado.\n")

        self.salvar()

    def devolver(self):

        self.listar()

        if not self.livros:
            return

        indice = int(input("Número do livro: ")) - 1

        self.livros[indice].disponivel = True

        self.salvar()

        print("Livro devolvido!\n")

    def excluir(self):

        self.listar()

        if not self.livros:
            return

        indice = int(input("Número do livro: ")) - 1

        self.livros.pop(indice)

        self.salvar()

        print("Livro removido!\n")

    def salvar(self):

        dados = []

        for livro in self.livros:
            dados.append(livro.to_dict())

        with open("dados.json", "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)

    def carregar(self):

        if not os.path.exists("dados.json"):
            return

        with open("dados.json", "r", encoding="utf-8") as arquivo:

            dados = json.load(arquivo)

            for item in dados:

                livro = Livro(item["titulo"], item["autor"])
                livro.disponivel = item["disponivel"]

                self.livros.append(livro)