"""Fixtures compartilhadas pelos testes."""

import logging
from collections.abc import Iterator

import pytest

from banco_questoes.config import Configuracoes
from banco_questoes.logs import NOME_LOGGER


@pytest.fixture
def configuracoes(monkeypatch: pytest.MonkeyPatch) -> Configuracoes:
    """Configuração padrão, independente da máquina.

    Ignora o `.env` (`_env_file=None`) e as variáveis `BQ_*` exportadas no terminal.
    """
    monkeypatch.delenv("BQ_NIVEL_LOG", raising=False)
    return Configuracoes(_env_file=None)


@pytest.fixture(autouse=True)
def restaura_logger() -> Iterator[None]:
    """`criar_app` muda o nível do logger da aplicação, que é global; devolve o nível ao final."""
    logger = logging.getLogger(NOME_LOGGER)
    nivel_original = logger.level
    yield
    logger.setLevel(nivel_original)
