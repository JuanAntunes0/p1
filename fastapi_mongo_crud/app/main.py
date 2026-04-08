from fastapi import FastAPI
from app.routes import livro_routes

app = FastAPI()

app.include_router(livro_routes.router)
