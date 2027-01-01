"""Montagem da aplicação FastAPI.

Não há `app` global: quem precisa da aplicação chama `criar_app()`. Os testes criam uma
aplicação nova por teste, e o uvicorn a cria com `--factory`.
"""

from importlib.metadata import version

from fastapi import FastAPI

from banco_questoes.api.saude import roteador as roteador_saude
from banco_questoes.config import Configuracoes
from banco_questoes.logs import configurar_logging


def criar_app(configuracoes: Configuracoes | None = None) -> FastAPI:
    """Cria a aplicação, aplica a configuração e registra as rotas.

    Sem argumento, lê a configuração do ambiente (é o caso do uvicorn). Os testes passam
    uma configuração pronta.
    """
    if configuracoes is None:
        configuracoes = Configuracoes()
    configurar_logging(configuracoes.nivel_log)

    # A versão vive só no pyproject.toml; aqui ela é lida do pacote instalado pelo uv.
    app = FastAPI(title="Banco de Questões AED1", version=version("banco-questoes"))
    app.include_router(roteador_saude)
    return app
