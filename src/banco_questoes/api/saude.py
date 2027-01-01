"""Rota de saúde da API.

É uma das duas rotas públicas do projeto (a outra será `POST /auth/login`): não exige autenticação.
"""

from fastapi import APIRouter

roteador = APIRouter(tags=["saude"])


@roteador.get(
    "/saude",
    summary="Verifica se a API está no ar",
    description="Responde 200 enquanto a aplicação estiver de pé. Não exige autenticação.",
)
def saude() -> dict[str, str]:
    return {"status": "ok"}
