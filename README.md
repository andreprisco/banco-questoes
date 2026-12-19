# Banco de Questões AED1

API REST para professores e monitores de **Algoritmos e Estruturas de Dados I** (FURG) cadastrarem, revisarem e reaproveitarem questões discursivas, montarem listas e exportarem em LaTeX e DOCX.

> **Situação:** em construção. Este repositório começou só com os documentos; o código chega issue por issue, a partir do marco **M0 Fundação**. Os comandos para rodar o projeto entram aqui na issue #1.

## Como o projeto é desenvolvido

É também um projeto didático de **desenvolvimento agêntico**: cada issue é implementada numa sessão do [Claude Code](https://docs.claude.com/en/docs/claude-code/overview), que trabalha com a conta de máquina `andreprisco-agente` e abre um pull request. O Prof. André Prisco Vargas revisa e aprova cada PR; nada entra na `main` sem essa aprovação.

| Onde | O quê |
|---|---|
| [`docs/requisitos.md`](docs/requisitos.md) | Visão, casos de uso, ciclo de vida da questão, regras de negócio e decisões |
| [`docs/adr/`](docs/adr/) | Decisões de arquitetura (ADRs) |
| [`docs/backlog.md`](docs/backlog.md) | Plano inicial, Definition of Ready e Definition of Done |
| [Issues](../../issues) e [marcos](../../milestones) | Andamento do trabalho (a fonte da verdade) |
| [`CLAUDE.md`](CLAUDE.md) e [`.claude/`](.claude/) | Instruções e permissões do agente |

## Pilha

Python 3.12 · FastAPI · PostgreSQL 17 · psycopg 3 · uv · ruff · mypy · pytest · dbmate · Docker Compose · GitHub Actions · Pandoc.
