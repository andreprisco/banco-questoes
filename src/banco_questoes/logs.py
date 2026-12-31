"""Logging da aplicação.

Tudo o que a aplicação registra usa o logger `banco_questoes` ou um filho dele
(`logging.getLogger(__name__)` dentro do pacote). O logger raiz não é alterado, para não
interferir no uvicorn nem na captura de logs do pytest.
"""

import logging

from banco_questoes.config import NivelLog

NOME_LOGGER = "banco_questoes"
FORMATO = "%(asctime)s %(levelname)s %(name)s: %(message)s"


def configurar_logging(nivel: NivelLog) -> None:
    """Define o nível do logger da aplicação e garante uma saída no terminal.

    Pode ser chamada várias vezes (uma por `criar_app`): o handler só é criado na primeira.
    """
    logger = logging.getLogger(NOME_LOGGER)
    logger.setLevel(nivel)
    if not logger.handlers:
        saida = logging.StreamHandler()
        saida.setFormatter(logging.Formatter(FORMATO))
        logger.addHandler(saida)
