"""Portão de qualidade (I01): o mypy, com a configuração do projeto, reprova um erro de tipo.

O teste roda o mypy num arquivo temporário, fora de `src/` e `tests/`, para que o erro
proposital nunca entre no `make check` normal. Ele não chama `make check`, então não há
recursão. Que o alvo `check` de fato chama o `typecheck` é mostrado na demonstração do PR.
"""

import subprocess
import sys
from pathlib import Path

CONFIG_DO_PROJETO = Path(__file__).resolve().parents[1] / "pyproject.toml"

CODIGO_COM_ERRO = "def dobro(x: int) -> int:\n    return str(x)\n"
CODIGO_CORRETO = "def dobro(x: int) -> int:\n    return x * 2\n"


def _rodar_mypy(pasta: Path, codigo: str) -> subprocess.CompletedProcess[str]:
    """Grava `codigo` em `pasta/exemplo.py` e o verifica com o mypy do projeto."""
    arquivo = pasta / "exemplo.py"
    arquivo.write_text(codigo, encoding="utf-8")
    comando = [
        sys.executable,
        "-m",
        "mypy",
        "--config-file",
        str(CONFIG_DO_PROJETO),
        "--cache-dir",
        str(pasta / "cache_mypy"),
        str(arquivo),
    ]
    return subprocess.run(comando, capture_output=True, text=True, check=False, cwd=pasta)


def test_i01_erro_de_tipo_proposital_reprovado_pelo_mypy(tmp_path: Path) -> None:
    resultado = _rodar_mypy(tmp_path, CODIGO_COM_ERRO)

    # Código 1 = o mypy achou erro de tipo. Código 2 seria falha de configuração ou travamento.
    assert resultado.returncode == 1, resultado.stdout + resultado.stderr
    assert "exemplo.py:2: error:" in resultado.stdout
    assert "[return-value]" in resultado.stdout


def test_i01_mypy_aprova_codigo_correto(tmp_path: Path) -> None:
    # Controle: com a mesma configuração, o código correto passa. Assim a reprovação
    # acima vem do erro, e não de uma configuração quebrada.
    resultado = _rodar_mypy(tmp_path, CODIGO_CORRETO)

    assert resultado.returncode == 0, resultado.stdout + resultado.stderr
