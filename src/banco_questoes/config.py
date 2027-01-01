"""Configuração da aplicação, lida das variáveis de ambiente.

Cada variável tem o prefixo `BQ_` e aparece no `.env.example`. O arquivo `.env`, se existir na
pasta de onde a aplicação é iniciada, é lido também; uma variável exportada no terminal vale
mais do que a do `.env`.
"""

from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

NivelLog = Literal["DEBUG", "INFO", "WARNING", "ERROR"]


class Configuracoes(BaseSettings):
    """Configurações da aplicação. Um valor inválido impede a aplicação de subir."""

    model_config = SettingsConfigDict(env_prefix="BQ_", env_file=".env", env_file_encoding="utf-8")

    nivel_log: NivelLog = "INFO"
    """Nível do logger da aplicação (`BQ_NIVEL_LOG`). Não afeta os logs do próprio uvicorn."""
