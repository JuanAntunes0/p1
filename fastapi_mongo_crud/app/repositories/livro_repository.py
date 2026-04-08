from app.database.connection import db
from bson import ObjectId

collection = db["livros"]

def serialize(livro):
    livro["_id"] = str(livro["_id"])
    return livro

def criar_livro(livro):
    result = collection.insert_one(livro)
    return str(result.inserted_id)

def listar_livros():
    return [serialize(l) for l in collection.find()]

def deletar_livro(id):
    return collection.delete_one({"_id": ObjectId(id)})
