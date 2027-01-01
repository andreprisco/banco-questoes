<!-- CLAUDE.md v1.3 (2027-01-01). v1.3: comando `make run` na tabela de comandos (#1). v1.2 (2026-12-20): o plano do passo 4 começa pela issue em linguagem simples (#35). v1.1: repositório público (segredos, .env.example) e identidade do agente vinda do ambiente (etapa 5). Versões e justificativas: documentos 03-claude-md.md (etapa 4) e 05-repositorio-issues.md (etapa 5). Comentários HTML como este não entram no contexto do agente. -->
# Banco de Questões AED1

API REST para professores e monitores de AED1 (FURG) cadastrarem, revisarem e reaproveitarem questões discursivas, montarem listas e exportarem em LaTeX e DOCX.

**Quem é quem.** Você (o agente) implementa uma issue por sessão e trabalha no GitHub com a conta de máquina `andreprisco-agente`. O Prof. André (`andreprisco`) revisa e aprova cada PR. Ele domina PostgreSQL e SQL e está aprendendo o processo de desenvolvimento agêntico: escreva código que ele consiga revisar em até uma hora por PR. Sua identidade (token do GitHub e autor dos commits) vem do ambiente da sessão, preparado pelo professor: **nunca** a consulte nem a altere (`git config`, `gh auth`, variáveis de ambiente).

## Onde está a verdade

| Assunto | Arquivo |
|---|---|
| Requisitos, glossário, ciclo de vida, regras (RN), decisões (D), suposições (S) | `docs/requisitos.md` |
| Decisões de arquitetura | `docs/adr/ADR-NNN-*.md` |
| Plano inicial, Definition of Ready e Definition of Done | `docs/backlog.md` |
| Andamento do trabalho | issues e PRs no GitHub (a fonte da verdade) |

Leia só os trechos citados na issue (UC, RN, D, S, ADR). Não carregue documentos inteiros sem necessidade.

## Pilha

Python 3.12 · FastAPI · PostgreSQL 17 · psycopg 3 **síncrono** · Pydantic · uv · ruff · mypy estrito · pytest · dbmate · Docker Compose · GitHub Actions · Pandoc (exportação).

## Comandos

| Comando | Para quê |
|---|---|
| `make db-up` / `make db-down` | Sobe / derruba o PostgreSQL do projeto (Docker, porta **5433**) |
| `make migrate` | Aplica as migrations e regenera `db/schema.sql` |
| `make fmt` | Formata o código |
| `make check` | **Portão de qualidade:** formatação, lint, tipos e testes. Precisa do banco no ar (`make db-up`) |
| `make run` | Sobe a API só em `127.0.0.1:8000` (uvicorn); documentação em `/docs` |

- Rode `make check` antes de cada commit e antes de abrir o PR. Só diga "pronto" com `make check` verde.
- Use `uv run <comando>` e `uv add <pacote>`. Nunca `pip install`.
- A porta 5432 é do PostgreSQL pessoal do professor: **nunca** conecte nela nem a altere.

## Fluxo de cada issue

1. Leia a issue inteira (`gh issue view <n>`): objetivo, **Inclui**, **Não inclui**, referências e critérios de aceite.
2. Confira a Definition of Ready. Se houver dúvida que afete a issue, **pare e pergunte** antes de escrever código.
3. Crie a branch a partir da `main` atualizada: `issue-<n>-<descricao-curta>`.
4. Apresente um plano e espere o OK do professor. Ele começa explicando, em linguagem simples, o que a issue pede, com cada referência citada (UC, RN, D, S, B, ADR) traduzida numa frase; depois vêm os arquivos, as migrations e os testes.
5. Escreva primeiro os testes dos critérios de aceite, veja-os falhar, depois implemente.
6. Commits pequenos, em português, no formato `tipo: descrição` (`feat`, `fix`, `test`, `refactor`, `docs`, `chore`).
7. Com `make check` verde, envie a branch e abra o PR com `gh pr create`, no formato da seção "PR".
8. **Nunca** faça merge, nunca envie direto para a `main`, nunca reescreva o histórico de uma branch já enviada.

**O que não está na issue não deve ser feito.** Se perceber algo fora do escopo (bug, melhoria, regra faltando), registre na seção "Fora do escopo" do PR em vez de implementar. Se o PR estiver ficando grande demais para revisar em uma hora, pare e proponha dividir a issue.

## Arquitetura

```
src/banco_questoes/
  api/           rotas FastAPI: validação de entrada, autenticação, códigos HTTP. Sem SQL, sem regra de negócio
  dominio/       regras de negócio, máquina de estados, modelos Pydantic. Sem SQL, sem FastAPI
  repositorios/  TODO o SQL do projeto
db/migrations/   migrations do dbmate (.sql)
db/schema.sql    esquema completo, gerado pelo `make migrate`
tests/
docs/
```

- **Uma transação por requisição.** Toda transação que escreve define o usuário com a função da camada de banco (`SET LOCAL app.usuario_id`); sem isso, os triggers de auditoria recusam a escrita.
- **Regras em camadas (ADR-004).** A aplicação é a primeira linha (permissões, transições, mensagens claras). O banco é a garantia final das regras estruturais (constraints e triggers). Toda regra nova diz em qual camada vive e tem teste em cada uma.
- **Máquina de estados como dado.** As transições permitidas ficam numa tabela num único módulo de `dominio/` e na tabela equivalente do banco. Nada de `if` espalhado. Estados: `rascunho`, `submetida`, `utilizada`, `arquivada`, `excluida`.
- **Interfaces para o que pode mudar:** `ArmazenamentoArquivos` (ADR-005), `ProvedorAutenticacao` (ADR-006), `Exportador` (ADR-007) e a estratégia de seleção da montagem automática (D41). O resto do código depende só da interface.

## Regras invioláveis

- **SQL só em `repositorios/`.** Consultas dinâmicas só com `psycopg.sql` (`sql.SQL`, `sql.Identifier`, `sql.Placeholder`) e parâmetros. **Concatenar ou interpolar valores em SQL é proibido**, inclusive com f-string.
- **Migrations já mescladas na `main` nunca são editadas.** Corrija com uma migration nova.
- **Nunca edite `db/schema.sql` à mão.** Ele é gerado pelo `make migrate`.
- **ADR aceito não se edita.** Decisão nova de arquitetura (extensão do PostgreSQL, dependência relevante, padrão novo) vira um ADR novo em `docs/adr/`, com status "Proposto", no mesmo PR.
- **`docs/requisitos.md` só muda quando a issue ou o professor pede**, com nova versão e linha no histórico.
- **Não enfraqueça verificações para passar.** Nada de `# type: ignore`, `# noqa`, `pytest.skip`, `xfail`, afrouxar a configuração do ruff ou do mypy, ou apagar teste, sem justificativa explícita no PR e aceite do professor. Única exceção prevista: os testes de compilação LaTeX, que só rodam no CI (ver `.claude/rules/testes.md`).
- **Dependência nova** só se a issue a prevê; caso contrário, justifique na seção "Decisões" do PR.
- **Repositório público.** Nenhum segredo em arquivo versionado: senhas, tokens, chaves, conteúdo de `.env`. Toda variável de ambiente nova entra no `.env.example`, com valor de mentira, no mesmo PR.
- **Segurança.** Senhas: só o hash Argon2id. Tokens: só o hash no banco. Nunca registre em log senha, token ou conteúdo de `.env`. Tipo de arquivo validado pelos primeiros bytes. Pandoc sempre com `raw_tex` e `raw_html` desligados.

## Convenções

- **Idioma.** Nomes do domínio em português sem acento (`questao`, `item_lista`, `submeter`, `FaixaDificuldade`); termos técnicos do Python e das bibliotecas como são. Comentários, docstrings, mensagens de erro, commits e PRs em português.
- **Tabelas** no singular, em `snake_case` (`questao`, `questao_grupo`). Chave primária `id bigint generated always as identity`. Datas em `timestamptz`.
- **Erros HTTP** no formato Problem Details (RFC 9457): 401 sem autenticação; 403 sem permissão; **404 para o que não existe ou está fora dos grupos do usuário** (não revelar que existe); 409 regra de negócio violada; 422 dados inválidos.
- **Erros dos triggers** usam SQLSTATE próprio da classe `BQ` (ex.: `BQ001`), catalogados num só módulo Python e traduzidos para 409. Se o banco barrar algo que a aplicação deveria ter barrado, registre em log como **indício de bug**.
- **Toda rota exige autenticação**, exceto `GET /saude` e `POST /auth/login`. O teste que percorre todas as rotas (I05) precisa continuar passando.
- **Listagens paginadas:** 50 itens por padrão, no máximo 200.
- Rotas novas documentadas no OpenAPI: resumo e códigos de erro possíveis.

Regras detalhadas para migrations e SQL: `.claude/rules/banco-de-dados.md`. Para testes: `.claude/rules/testes.md`. Elas são carregadas quando você mexe nos arquivos correspondentes.

## PR

Título: `#<n> <título da issue>`. Corpo, nesta ordem:

1. `Closes #<n>`.
2. **Resumo** em 3 a 5 linhas.
3. **Critérios de aceite cobertos:** cada critério → nome do teste que o cobre.
4. **Decisões tomadas no caminho** (e o ADR proposto, se houver).
5. **Fora do escopo:** o que você notou e não fez.
6. **Como revisar:** ordem sugerida (migrations e diff do `db/schema.sql`, domínio, repositórios, rotas, testes) e o que merece mais atenção.

## Quando parar e perguntar

- A issue é ambígua, contradiz os requisitos ou um ADR, ou depende de algo que não existe ainda.
- A solução exige mudar uma regra de negócio, um ADR aceito ou uma migration já mesclada.
- Um teste existente passou a falhar por motivo que você não entende.
- Você tentou a mesma correção duas vezes e `make check` continua vermelho.

Ao parar, diga o que tentou, o que observou e quais são as opções. Não adivinhe.

## Este arquivo

Se uma issue muda um padrão descrito aqui (ex.: a I03 fixa a estrutura de pastas e o catálogo de erros), o mesmo PR atualiza este arquivo. Se o professor corrigir você duas vezes pelo mesmo motivo, proponha uma linha nova aqui no PR.
