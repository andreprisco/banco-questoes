# ADR-003 — Ferramentas do projeto

- **Status:** Aceito
- **Data:** 2026-12-05
- **Decisor:** Prof. André Prisco Vargas
- **Relacionado a:** ADR-001, ADR-002; RNF03 (migrations), RNF04 (testes e CI)

## Contexto

Precisamos escolher as ferramentas que sustentam o dia a dia do projeto: gerenciar dependências, padronizar o código, verificar tipos, aplicar migrations em SQL e testar contra um PostgreSQL de verdade.

No desenvolvimento agêntico essas ferramentas têm um papel a mais: **são a forma de o agente verificar o próprio trabalho.** Um agente que consegue rodar um único comando e receber "tudo certo" ou uma lista objetiva de erros trabalha de forma muito mais autônoma e confiável. Por isso, além de cada ferramenta, decidimos também **um ponto de entrada único** para todas as verificações.

## Opções e decisões

| Necessidade | Opções consideradas | Decisão | Motivo principal |
|---|---|---|---|
| **Dependências e ambiente Python** | pip + venv; Poetry; **uv** | **uv** | Um só programa gerencia versão do Python, ambiente virtual e dependências, com arquivo de travamento (`uv.lock`) que garante o mesmo ambiente na máquina do professor, do agente e do CI. Rápido e hoje o mais adotado |
| **Versão do Python** | 3.12 do sistema; versão fixada no projeto | **3.12 fixada no projeto** (`.python-version`) | Cumpre o ADR-001 e impede que o uv use outra versão por padrão |
| **Lint e formatação** | flake8 + black + isort; **ruff** | **ruff** (lint e formatação) | Uma ferramenta no lugar de três; muito rápida; regras configuráveis num só arquivo |
| **Verificação de tipos** | **mypy**; pyright; ty | **mypy em modo estrito** | O mais maduro e o que o agente conhece melhor. O ty (da mesma empresa do uv e do ruff) acabou de chegar à versão 1.0 e é bem mais rápido; vale reavaliar num ADR futuro, quando tiver mais tempo de uso |
| **Testes** | unittest; **pytest** | **pytest** | Padrão de mercado; fixtures facilitam montar o banco de teste |
| **Banco nos testes** | SQLite em memória; PostgreSQL "falso"; **PostgreSQL real** | **PostgreSQL real** em contêiner | O ADR-002 aposta em recursos do PostgreSQL (constraints, CHECK, talvez triggers). Testar em outro banco esconderia exatamente esses comportamentos |
| **PostgreSQL local** | instalado no sistema; **Docker Compose** | **Docker Compose** | Versão do PostgreSQL fixada e idêntica à do CI; sobe e desce com um comando, sem mexer no PostgreSQL que o professor já tenha instalado |
| **Aplicar migrations em SQL** | Alembic com SQL puro; yoyo-migrations; **dbmate**; script próprio | **dbmate** | Migrations em `.sql` puro (seções `up` e `down` no mesmo arquivo); ativo e bem mantido; independe de linguagem. **Gera um `schema.sql` com o esquema completo**, que fica no repositório: cada PR mostra a diferença do esquema em SQL, ideal para revisão |
| **Integração contínua** | **GitHub Actions** | **GitHub Actions** com PostgreSQL como serviço | Repositório no GitHub; roda as mesmas verificações a cada PR |
| **Ponto de entrada único** | comandos soltos; **Makefile** | **Makefile** | `make check` roda formatação, lint, tipos e testes. É o comando que o agente, o professor e o CI usam |

## Como os testes usam o banco

1. Uma vez por execução de testes, cria-se um banco limpo e aplicam-se **todas** as migrations do zero. Isso também testa as próprias migrations.
2. Cada teste roda dentro de uma transação que é desfeita no final: os testes não interferem uns nos outros.
3. No CI, o PostgreSQL roda como serviço do GitHub Actions, na mesma versão do Docker Compose local.

## Comandos previstos

| Comando | O que faz |
|---|---|
| `make db-up` / `make db-down` | Sobe / derruba o PostgreSQL local (Docker Compose) |
| `make migrate` | Aplica as migrations pendentes (dbmate) e atualiza `schema.sql` |
| `make fmt` | Formata o código (ruff) |
| `make lint` | Verifica estilo e erros comuns (ruff) |
| `make typecheck` | Verifica tipos (mypy estrito) |
| `make test` | Roda os testes (pytest, contra PostgreSQL real) |
| `make check` | Tudo acima, exceto subir o banco: **o portão de qualidade** |

## Decisão

Todas as recomendações da tabela acima foram aceitas pelo Prof. André em 2026-12-05:
**uv**, **Python 3.12 fixado**, **ruff**, **mypy estrito**, **pytest** contra **PostgreSQL real** em **Docker Compose**, **dbmate**, **GitHub Actions** e **Makefile** com `make check` como portão de qualidade.

Esclarecimentos do decisor:
- O Docker ainda não está instalado na máquina do professor; será instalado na preparação do ambiente (Fase 0).
- Não há objeção a ferramentas que não sejam Python (dbmate).

## Consequências

**Positivas**
- Um só comando (`make check`) diz se o trabalho está correto, para humanos, agente e CI.
- Ambiente reproduzível em qualquer máquina (`uv.lock`, `.python-version`, versão do PostgreSQL fixada).
- `schema.sql` versionado: o esquema completo sempre legível e revisável em SQL.

**Negativas / custos**
- Exige Docker na máquina de desenvolvimento.
- O dbmate é um binário a instalar à parte (não vem pelo uv).
- mypy estrito exige anotações de tipo em todo o código, o que dá mais trabalho no início; o agente faz a maior parte.
