"""Configuração por variáveis de ambiente (I01): BQ_NIVEL_LOG."""

import logging

import pytest
from pydantic import ValidationError

from banco_questoes.app import criar_app
from banco_questoes.config import Configuracoes
from banco_questoes.logs import NOME_LOGGER


def test_i01_nivel_log_lido_do_ambiente(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BQ_NIVEL_LOG", "DEBUG")

    assert Configuracoes(_env_file=None).nivel_log == "DEBUG"


def test_i01_nivel_log_padrao_info(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("BQ_NIVEL_LOG", raising=False)

    assert Configuracoes(_env_file=None).nivel_log == "INFO"


def test_i01_nivel_log_invalido_recusado(monkeypatch: pytest.MonkeyPatch) -> None:
    # Só os quatro valores em maiúsculas são aceitos.
    monkeypatch.setenv("BQ_NIVEL_LOG", "debug")

    with pytest.raises(ValidationError, match="nivel_log"):
        Configuracoes(_env_file=None)


def test_i01_criar_app_aplica_nivel_log() -> None:
    criar_app(Configuracoes(_env_file=None, nivel_log="WARNING"))

    assert logging.getLogger(NOME_LOGGER).level == logging.WARNING


def test_i01_criar_app_nao_duplica_saida_de_log(configuracoes: Configuracoes) -> None:
    # Os testes criam uma aplicação por teste: o handler não pode ser acrescentado a cada vez.
    criar_app(configuracoes)
    criar_app(configuracoes)

    assert len(logging.getLogger(NOME_LOGGER).handlers) == 1
