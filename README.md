# Banco de Questões AED1

API REST para professores e monitores de **Algoritmos e Estruturas de Dados I** (FURG) cadastrarem, revisarem e reaproveitarem questões discursivas, montarem listas e exportarem em LaTeX e DOCX.

> **Situação:** em construção. Este repositório começou só com os documentos; o código chega issue por issue, a partir do marco **M0 Fundação**. A issue #1 trouxe o esqueleto do projeto e o portão de qualidade (`make check`); o banco de dados chega na #2.

## Como rodar

Pré-requisitos: `git`, [uv](https://docs.astral.sh/uv/) (o CI usa a versão 0.13.13) e `make`. O uv instala o Python 3.12 se ele não estiver na máquina. Docker e dbmate passam a ser necessários com o banco de dados, na issue #2.

```bash
git clone https://github.com/andreprisco/banco-questoes.git   # baixa o repositório
cd banco-questoes       # entra na pasta do projeto
uv sync                # cria o .venv com o Python 3.12 e as dependências exatas do uv.lock
cp .env.example .env   # opcional: configuração local (o .env nunca é versionado)
make run               # sobe a API em http://127.0.0.1:8000; documentação em /docs
```

| Comando | O que faz |
|---|---|
| `make fmt` | Formata o código com o ruff (ordena os imports e aplica o estilo). **Altera arquivos** |
| `make lint` | Verifica a formatação e o lint com o ruff, sem alterar nada |
| `make typecheck` | Verifica os tipos com o mypy em modo estrito |
| `make test` | Roda os testes com o pytest |
| `make check` | **Portão de qualidade:** `lint`, `typecheck` e `test`. Nunca altera arquivos. É o que o CI roda em todo PR |
| `make run` | Sobe a API só nesta máquina (`127.0.0.1:8000`), com o uvicorn |

### Configuração

A aplicação lê variáveis de ambiente com o prefixo `BQ_` e, se existir, o arquivo `.env`. Uma variável exportada no terminal vale mais do que a do `.env`. O `.env` é estrito: uma linha que a aplicação não conhece (inclusive um nome digitado errado) impede a aplicação de subir. Todas as variáveis estão no [`.env.example`](.env.example).

| Variável | Valores | Padrão |
|---|---|---|
| `BQ_NIVEL_LOG` | `DEBUG`, `INFO`, `WARNING` ou `ERROR`: nível do log da aplicação (os logs do próprio uvicorn não mudam) | `INFO` |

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
