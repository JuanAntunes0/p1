from fastapi import APIRouter
from app.schemas.livro_schema import Livro
from app.services import livro_service

router = APIRouter()

@router.post("/livros")
def criar_livro(livro: Livro):
    return {"id": livro_service.criar(livro.model_dump())}

@router.get("/livros")
def listar_livros():
    return livro_service.listar()

@router.delete("/livros/{id}")
def deletar_livro(id: str):
    return livro_service.deletar(id)
