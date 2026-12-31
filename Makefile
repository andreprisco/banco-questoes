# Banco de Questões AED1 — comandos do projeto (ADR-003).
# `make check` é o portão de qualidade: só verifica, nunca altera arquivos.
# `--locked` faz o comando falhar se o uv.lock estiver desatualizado, em vez de reescrevê-lo.

UV_RUN := uv run --locked

.PHONY: fmt lint typecheck test check run

## Formata o código: ordena os imports e aplica o estilo do ruff (altera arquivos).
fmt:
	$(UV_RUN) ruff check --select I --fix .
	$(UV_RUN) ruff format .

## Verifica a formatação (sem alterar nada) e o lint.
lint:
	$(UV_RUN) ruff format --check .
	$(UV_RUN) ruff check .

## Verifica os tipos (mypy estrito).
typecheck:
	$(UV_RUN) mypy

## Roda os testes.
test:
	$(UV_RUN) pytest

## Portão de qualidade: formatação, lint, tipos e testes.
check: lint typecheck test

## Sobe a API só nesta máquina (127.0.0.1:8000); documentação em http://127.0.0.1:8000/docs.
## --factory: o uvicorn chama criar_app(), que lê a configuração do ambiente e do .env.
run:
	$(UV_RUN) uvicorn --factory banco_questoes.app:criar_app --host 127.0.0.1 --port 8000
