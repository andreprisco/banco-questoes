# ADR-002 — Acesso ao banco e migrations

- **Status:** Aceito
- **Data:** 2026-12-05
- **Decisor:** Prof. André Prisco Vargas
- **Relacionado a:** ADR-001; RNF03 (migrations versionadas — ajustado na v1.3 dos requisitos)

## Contexto

Precisamos decidir como o código Python conversa com o PostgreSQL e como o esquema do banco evolui. O modelo tem particularidades que pesam nessa escolha:

- Tabelas de associação **com atributos próprios** (ItemLista: ordem e pontuação).
- Relações N:N entre questão, grupo e tema, e entre lista e grupo.
- Regras que precisam rodar **dentro de uma transação** (ex.: adicionar questão à lista e mudar o estado dela para utilizada, ao mesmo tempo).
- Auto-referência (questão clonada de outra questão).
- Consultas com muitos filtros opcionais (busca, montagem automática de listas).

Carga esperada: poucos usuários simultâneos (professores e monitores de uma disciplina).

**Perfil de quem revisa o código:** o Prof. André tem **ampla experiência com PostgreSQL e SQL** e **nenhuma experiência com ORMs**. No desenvolvimento agêntico, o agente escreve o código e o humano revisa. A capacidade de revisão do humano é, portanto, um fator de decisão de primeira ordem. Além disso, o projeto foi escolhido para ficar dentro da zona de conforto técnica do professor, concentrando o aprendizado no processo.

## Fatores de decisão

1. **Capacidade de revisão pelo professor** (fator decisivo)
2. Capacidade de expressar o modelo acima sem gambiarras
3. Popularidade e documentação (o agente conhece melhor o que é muito usado)
4. Segurança (sem injeção de SQL)
5. Simplicidade para testar

## Opções consideradas

### Opção A — SQLAlchemy 2.x (ORM tipado) + Alembic
Modelos do banco declarados em Python; esquemas da API em Pydantic, separados; migrations geradas pelo Alembic.
- ✔ Padrão de mercado; expressa todo o modelo; geração automática de migrations.
- ✘ O SQL efetivamente executado fica escondido atrás do ORM. Sem experiência com ORM, o professor não consegue avaliar com segurança o que o agente escreve (consultas ineficientes, carregamento excessivo, relações mal configuradas).
- ✘ Uma segunda tecnologia nova disputando atenção com o aprendizado do processo.

### Opção B — SQLModel + Alembic
Uma única classe como modelo do banco e esquema da API.
- ✔ Menos código nos casos simples.
- ✘ Herda os problemas de revisão da opção A e se complica nos pontos fortes deste domínio (associações com atributos, regras de domínio).

### Opção C — SQL escrito à mão (psycopg 3) + migrations em SQL ✅
SQL explícito numa camada de repositório; resultados convertidos para modelos Pydantic; migrations como arquivos `.sql` versionados.
- ✔ O professor revisa cada consulta e cada migration com total domínio.
- ✔ Controle total sobre o SQL e sobre recursos do PostgreSQL (constraints, CHECK, triggers).
- ✔ O código repetitivo, principal custo desta opção, é escrito pelo agente; o custo se desloca da escrita para a revisão, que é o ponto forte do professor.
- ✘ Mais volume de código para revisar.
- ✘ Sem geração automática de migrations: cada mudança de esquema é escrita à mão (pelo agente) e revisada.
- ✘ Consultas dinâmicas exigem disciplina para não concatenar strings (risco de injeção de SQL).

### Opção D — SQLAlchemy Core (sem ORM) + Alembic
Construtor de SQL em Python, quase um para um com o SQL; o SQL gerado pode ser impresso.
- ✔ Facilita consultas dinâmicas com segurança; meio-termo entre A e C.
- ✘ Ainda é uma camada nova a aprender; o professor revisaria Python que gera SQL, e não SQL.

### Sub-decisão — síncrono ou assíncrono
O modo assíncrono só compensa com muitas requisições simultâneas esperando entrada e saída, o que não é o caso. Ele acrescenta armadilhas que um agente comete com facilidade e que são difíceis de revisar.

## Decisão

**Opção C, em modo síncrono:**

1. Acesso ao banco com **psycopg 3**, em modo síncrono.
2. **Todo SQL fica numa camada de repositório.** Endpoints e regras de domínio nunca contêm SQL.
3. Resultados convertidos diretamente em **modelos Pydantic**.
4. **Consultas dinâmicas** são montadas exclusivamente com a composição segura do psycopg (`psycopg.sql`) e parâmetros. **Concatenar valores em strings SQL é proibido** (regra a ser registrada no CLAUDE.md).
5. **Migrations em arquivos `.sql` versionados**, numerados sequencialmente. A ferramenta que os aplica será definida no ADR-003 (ferramentas do projeto).

## Consequências

**Positivas**
- Toda interação com o banco é revisável pelo professor, em SQL.
- Abre a possibilidade de proteger regras de negócio no próprio banco (a avaliar no ADR-004: máquina de estados e invariante RN11).
- Código síncrono, mais fácil de ler, testar e revisar.

**Negativas / custos**
- Maior volume de código (repositórios, mapeamento de resultados).
- Migrations escritas à mão; exigem atenção na revisão e testes que apliquem todas as migrations num banco limpo.
- O requisito RNF03, que citava o Alembic pelo nome, foi ajustado para "migrations versionadas em SQL" (requisitos v1.3).

## Notas para o futuro

Ao final do projeto, pode-se fazer um **exercício de refatoração** migrando o acesso ao banco para SQLAlchemy (opção A ou D), como prática de refatoração agêntica. Se isso acontecer, será registrado num **novo ADR que substitui este**; este documento não é editado.
