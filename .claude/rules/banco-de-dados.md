---
paths:
  - "db/**"
  - "src/banco_questoes/repositorios/**"
---
<!-- Regra por caminho: só entra no contexto quando o agente mexe em migrations ou repositórios. v1.0 (2026-12-07). -->
# Banco de dados: migrations, triggers e SQL

## Migrations (dbmate)

- Crie com `dbmate new <descricao_em_snake_case>`: o nome do arquivo ganha o carimbo de data e hora.
- Cada arquivo tem `-- migrate:up` e `-- migrate:down`. O `down` desfaz exatamente o `up`, na ordem inversa.
- Uma migration por assunto. Não misture tabela nova com ajuste em tabela antiga sem necessidade.
- Depois de criar ou mudar uma migration, rode `make migrate` e inclua o `db/schema.sql` regenerado no commit.
- Migration já mesclada na `main` nunca é editada: corrija com outra migration.
- Extensão nova do PostgreSQL (ex.: `unaccent`, `pg_trgm`) exige ADR novo no mesmo PR.

## Triggers e funções PL/pgSQL

- No topo da migration, um comentário explica a regra protegida e cita a RN, D ou seção dos requisitos (ex.: `-- RN11: lista só pertence ao grupo G se todas as suas questões pertencem a G`).
- Erros com código próprio da classe `BQ`: `RAISE EXCEPTION '<mensagem em português>' USING ERRCODE = 'BQ001'`. Todo código novo entra no catálogo Python de erros, no mesmo PR.
- Regras que ficam temporariamente "quebradas" dentro de uma transação (pelo menos um grupo; RN11) usam *constraint trigger* `DEFERRABLE INITIALLY DEFERRED`.
- Triggers de auditoria leem `current_setting('app.usuario_id', true)` e recusam a operação se o valor estiver vazio.
- A tabela de auditoria não tem chave estrangeira para a questão: o registro sobrevive à remoção definitiva.

## Concorrência (RN11)

- Operações que afetam a RN11 travam as linhas com `SELECT ... FOR UPDATE`, sempre na mesma ordem: primeiro a(s) lista(s), depois a(s) questão(ões), cada conjunto em ordem crescente de `id`.

## SQL nos repositórios

- SQL explícito e legível: uma consulta por constante ou função, com nomes de colunas explícitos (nada de `SELECT *`).
- Parâmetros sempre com `%s` ou `%(nome)s`. Partes variáveis (colunas de ordenação, filtros opcionais) só com `psycopg.sql`.
- Resultado convertido em modelo Pydantic do domínio; o repositório não devolve tuplas soltas.
- Visibilidade por grupo é filtrada no SQL (o usuário só vê o que pertence a pelo menos um dos seus grupos).
- O repositório não abre nem fecha transações: usa a conexão da requisição.
