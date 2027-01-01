"""Montagem da aplicação (I01)."""

import tomllib
from pathlib import Path

from banco_questoes.app import criar_app
from banco_questoes.config import Configuracoes

PYPROJECT = Path(__file__).resolve().parents[1] / "pyproject.toml"


def test_i01_versao_da_api_vem_do_pyproject(configuracoes: Configuracoes) -> None:
    # A versão vive só no pyproject.toml; o OpenAPI mostra a mesma.
    versao = tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))["project"]["version"]

    assert criar_app(configuracoes).openapi()["info"]["version"] == versao
