"""GET /saude (I01): a rota pública que diz se a API está no ar."""

from fastapi.testclient import TestClient

from banco_questoes.app import criar_app
from banco_questoes.config import Configuracoes


def test_i01_get_saude_responde_200(configuracoes: Configuracoes) -> None:
    cliente = TestClient(criar_app(configuracoes))

    resposta = cliente.get("/saude")

    assert resposta.status_code == 200
    assert resposta.json() == {"status": "ok"}


def test_i01_saude_documentada_no_openapi(configuracoes: Configuracoes) -> None:
    operacao = criar_app(configuracoes).openapi()["paths"]["/saude"]["get"]

    assert operacao["summary"] == "Verifica se a API está no ar"
