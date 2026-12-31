"""Montagem da aplicação FastAPI.

Não há `app` global: quem precisa da aplicação chama `criar_app()`. Os testes criam uma
aplicação nova por teste, e o uvicorn a cria com `--factory`.
"""

from fastapi import FastAPI

from banco_questoes.api.saude import roteador as roteador_saude


def criar_app() -> FastAPI:
    """Cria a aplicação e registra as rotas."""
    app = FastAPI(title="Banco de Questões AED1", version="0.1.0")
    app.include_router(roteador_saude)
    return app
