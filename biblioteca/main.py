from biblioteca import Biblioteca

biblioteca = Biblioteca()

while True:

    print("===== BIBLIOTECA =====")

    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Emprestar livro")
    print("4 - Devolver livro")
    print("5 - Excluir livro")
    print("0 - Sair")

    opcao = input("Escolha: ")

    print()

    if opcao == "1":
        biblioteca.cadastrar()

    elif opcao == "2":
        biblioteca.listar()

    elif opcao == "3":
        biblioteca.emprestar()

    elif opcao == "4":
        biblioteca.devolver()

    elif opcao == "5":
        biblioteca.excluir()

    elif opcao == "0":
        print("Até logo!")
        break

    else:
        print("Opção inválida.\n")