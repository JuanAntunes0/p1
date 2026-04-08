from app.repositories import livro_repository

def criar(livro):
    return livro_repository.criar_livro(livro)

def listar():
    return livro_repository.listar_livros()

def deletar(id):
    return livro_repository.deletar_livro(id)
