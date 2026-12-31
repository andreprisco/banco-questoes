"""GET /saude (I01): a rota pública que diz se a API está no ar."""

from fastapi.testclient import TestClient

from banco_questoes.app import criar_app


def test_i01_get_saude_responde_200() -> None:
    cliente = TestClient(criar_app())

    resposta = cliente.get("/saude")

    assert resposta.status_code == 200
    assert resposta.json() == {"status": "ok"}


def test_i01_saude_documentada_no_openapi() -> None:
    operacao = criar_app().openapi()["paths"]["/saude"]["get"]

    assert operacao["summary"] == "Verifica se a API está no ar"
