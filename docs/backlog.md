# Banco de Questões AED1 — Backlog da v1

> **Versão:** 1.0 · **Data:** 2026-12-07 · **Status:** aprovado pelo Prof. André — linha de base para criar as issues no GitHub. Perguntas respondidas e suposições confirmadas.
> **Base:** requisitos v1.5 e ADR-001 a ADR-007.
> Destino final: as issues viram **issues do GitHub** (com marcos e etiquetas) na etapa 5; este documento vai para `docs/backlog.md` como o plano inicial. Depois disso, **o GitHub passa a ser a fonte da verdade** do andamento.

### Histórico de versões
| Versão | Data | Mudança |
|---|---|---|
| 0.1 | 2026-12-06 | Primeiro rascunho: 33 issues em 7 marcos, Definition of Ready / Done, rastreabilidade, 7 perguntas e 12 suposições |
| 0.2 | 2026-12-06 | Respostas P1–P6 incorporadas (requisitos v1.4, D34–D39): nova issue I34 (UC21); apagar lista vazia na I24; completude ampliada na I15; grupos editáveis no rascunho na I16/I17; clone só nos grupos do usuário na I20; busca textual + trecho na I23; montagem automática só sugere na I29. Novas suposições B13 e B14 |
| 1.0 | 2026-12-07 | P7 respondida (fundação feita como issues, pelo Claude Code). Suposições confirmadas, com três mudanças: B7 substituída por D40 (listas sem pontuação); B8 confirmada com registro da evolução futura D41 (montagem que equilibra a dificuldade) e interface de seleção na I29; B11 confirmada (já era decisão do ADR-006). B13 e B14 viraram S11 e S12 nos requisitos v1.5 |

---

## 1. Como ler este backlog

- **Uma issue = uma sessão do Claude Code = um PR.** Cada issue precisa caber numa sessão e gerar um PR que o professor consiga revisar com calma (meta: até ~1 hora de revisão).
- **Tamanho:** **P** (pequena, menos de uma sessão), **M** (uma sessão). Não há issues G: o que seria G foi dividido.
- **O texto da issue é o pedido ao agente.** Por isso cada uma diz o objetivo, o que inclui e o que **não** inclui, as referências (UC, RN, D, S, ADR) e os critérios de aceite. O que não está escrito não deve ser feito.
- **Critérios de aceite** são citados pelo caso de uso (ex.: "UC09, todos"). Quando um critério depende de uma tabela que só existirá depois, ele é marcado como **"completa"** na issue em que se torna testável.
- **Os números das issues são identificadores, não a ordem.** A ordem de execução é a da tabela da seção 4 (a I34 entrou depois, na v0.2). Ao criar as issues no GitHub, elas ganham a numeração do GitHub.

## 2. Princípios da ordenação

1. **Fundação antes de funcionalidade.** O agente precisa do portão de qualidade (`make check`) e do banco de teste antes de escrever a primeira regra. Sem isso ele não tem como verificar o próprio trabalho (ADR-003).
2. **Autenticação cedo.** Toda rota exige login (RNF02) e a auditoria por trigger exige `app.usuario_id` em toda escrita (ADR-004). Sem usuários, nada mais pode ser testado de verdade.
3. **Regra antes do endpoint.** Nas partes críticas, uma issue implementa a regra (no domínio e no banco, com testes exaustivos) e a seguinte a expõe na API: I14 → I15, I16 → I17, I24 → I25.
4. **Complexidade crescente.** As primeiras issues de domínio são cadastros simples. A I11 repete o padrão da I10 de propósito: é o primeiro teste de que o agente segue um padrão já estabelecido. A máquina de estados, a RN11 e a concorrência vêm depois que o fluxo de trabalho já estiver dominado.
5. **Um incremento demonstrável por marco.** Ao fim de cada marco existe algo que funciona de ponta a ponta.

## 3. Marcos

```mermaid
flowchart LR
    M0[M0 Fundação] --> M1[M1 Usuários e autenticação]
    M1 --> M2[M2 Grupos e cadastros]
    M2 --> M3[M3 Questões e ciclo de vida]
    M3 --> M4[M4 Listas]
    M4 --> M5[M5 Exportação]
    M5 --> M6[M6 Fechamento da v1]
```

| Marco | Issues | Ao final, dá para… |
|---|---|---|
| **M0 Fundação** | I01–I03 | rodar `make check` verde local e no CI; `GET /saude` responde e enxerga o banco |
| **M1 Usuários e autenticação** | I04–I08 | criar o primeiro admin, criar usuários, fazer login, trocar a senha provisória |
| **M2 Grupos e cadastros** | I09–I12 | administrar grupos, temas, tipos de resposta e faixas de dificuldade |
| **M3 Questões e ciclo de vida** | I13–I23 | cadastrar, editar, submeter, clonar, excluir, restaurar e buscar questões, com imagens |
| **M4 Listas** | I24–I29, I34 | montar listas (manual e sugestão automática), consultar onde cada questão foi usada, arquivar, compartilhar questões entre grupos |
| **M5 Exportação** | I30–I32 | exportar listas em LaTeX e DOCX, com templates próprios |
| **M6 Fechamento** | I33 | demonstrar o sistema inteiro com dados de exemplo |

## 4. Visão geral das issues

| ID | Título | Marco | Tam. | Depende de |
|---|---|---|:-:|---|
| I01 | Esqueleto do projeto e portão de qualidade | M0 | M | — |
| I02 | PostgreSQL no ambiente, nas migrations e nos testes | M0 | M | I01 |
| I03 | Camada de acesso ao banco e padrões da API | M0 | M | I02 |
| I04 | Usuários e primeiro administrador | M1 | M | I03 |
| I05 | Login, sessões e logout | M1 | M | I04 |
| I06 | Política de senhas e troca obrigatória | M1 | P | I05 |
| I07 | Bloqueio por tentativas de login | M1 | P | I05 |
| I08 | Gerenciar usuários (UC04) | M1 | M | I06 |
| I09 | Gerenciar grupos (UC05) | M2 | M | I08 |
| I10 | Gerenciar temas (UC01) | M2 | P | I05 |
| I11 | Gerenciar tipos de resposta (UC02) | M2 | P | I10 |
| I12 | Gerenciar faixas de dificuldade (UC03) | M2 | P | I05 |
| I13 | Cadastrar e consultar questão (UC07) | M3 | M | I09, I11 |
| I14 | Máquina de estados e auditoria (domínio + banco) | M3 | M | I13 |
| I15 | Submeter e devolver questão (UC09, UC10) | M3 | P | I14 |
| I16 | Imutabilidade por estado (domínio + banco) | M3 | M | I14 |
| I17 | Editar questão e gabaritos (UC08) | M3 | M | I16 |
| I18 | Armazenamento de arquivos e imagens no enunciado | M3 | M | I17 |
| I19 | Gabaritos de imagem | M3 | P | I18 |
| I20 | Clonar questão (UC12) | M3 | P | I19 |
| I21 | Excluir e restaurar — lixeira (UC13, UC14) | M3 | P | I16 |
| I22 | Esvaziar lixeira (UC15) | M3 | M | I19, I21 |
| I23 | Buscar questões (UC16) | M3 | M | I12, I21 |
| I24 | Listas e seus grupos (UC18, parte 1) | M4 | M | I13 |
| I25 | Itens da lista e invariante RN11 (UC18, parte 2) | M4 | M | I15, I24 |
| I34 | Consultar uso de uma questão (UC21) | M4 | P | I25 |
| I26 | Arquivar e desarquivar (UC11) | M4 | P | I25 |
| I27 | Compartilhar questão entre grupos (UC17) | M4 | M | I25 |
| I28 | Concorrência da RN11 | M4 | M | I27 |
| I29 | Montagem automática de listas (UC19) | M4 | M | I23, I25 |
| I30 | Exportação LaTeX (UC20, parte 1) | M5 | M | I19, I25 |
| I31 | Exportação DOCX (UC20, parte 2) | M5 | P | I30 |
| I32 | Templates por upload (UC06) | M5 | M | I31 |
| I33 | Dados de exemplo e teste de ponta a ponta | M6 | M | todas |

---

## 5. Issues

### M0 — Fundação

#### I01 — Esqueleto do projeto e portão de qualidade
`infra` · **M** · depende de: —
- **Objetivo.** Ter um projeto Python mínimo em que `make check` roda formatação, lint, tipos e testes, local e no CI.
- **Referências.** ADR-001, ADR-003; RNF04.
- **Inclui.** `uv` com `pyproject.toml` e `uv.lock`; `.python-version` = 3.12; ruff (lint e formato) e mypy estrito configurados; pytest; aplicação FastAPI com `GET /saude` → 200; configuração por variáveis de ambiente (pydantic-settings); Makefile com `fmt`, `lint`, `typecheck`, `test`, `check`; GitHub Actions rodando `make check` a cada PR; README com os comandos.
- **Não inclui.** Banco de dados; qualquer regra de domínio.
- **Aceite.** `make check` passa local e no CI; um erro de tipo proposital faz `make check` falhar; `GET /saude` testado.
- **Antes da I01 (etapa 5, decisão P7).** O repositório é criado com um commit inicial direto na branch principal, só com o README e os documentos em `docs/`. As issues, marcos e etiquetas são criados a partir deste backlog, e a proteção da branch é ligada (nada entra sem PR). A partir daqui, tudo passa por issue → sessão → PR → revisão, inclusive a fundação.
- **Nota.** Depois do merge, o professor acrescenta à proteção da branch a exigência de **CI verde**. Essa exigência só pode ser configurada depois que o CI já rodou uma vez, e é justamente o PR da I01 que o cria.

#### I02 — PostgreSQL no ambiente, nas migrations e nos testes
`infra` `banco` · **M** · depende de: I01
- **Objetivo.** Banco local e de teste idênticos ao do CI, migrations aplicadas pelo dbmate e testes isolados por transação.
- **Referências.** ADR-002, ADR-003; RNF03.
- **Inclui.** Docker Compose com PostgreSQL em versão fixada (a mesma no CI); dbmate; `make db-up`, `make db-down`, `make migrate`; primeira migration; `schema.sql` versionado; fixtures do pytest (banco limpo por execução, todas as migrations do zero, cada teste numa transação desfeita); PostgreSQL como serviço no CI; `GET /saude` passa a verificar a conexão.
- **Aceite.** O CI aplica as migrations do zero, executa `down` de todas e `up` de novo sem erro; o CI falha se `schema.sql` não estiver atualizado; dois testes que gravam o mesmo dado não interferem um no outro.

#### I03 — Camada de acesso ao banco e padrões da API
`infra` `banco` `api` · **M** · depende de: I02
- **Objetivo.** Fixar, antes da primeira funcionalidade, os padrões que todas as issues seguintes vão repetir.
- **Referências.** ADR-002 (decisão 1–4), ADR-004 (diretriz 4); suposição B5.
- **Inclui.** Estrutura de pastas (rotas, domínio, repositórios); conexão psycopg 3 síncrona com pool; uma transação por requisição; função para `SET LOCAL app.usuario_id`; formato padrão de erro (Problem Details, RFC 9457); faixa de códigos SQLSTATE próprios para os triggers e sua tradução para HTTP 409; log de "indício de bug" quando o banco barra algo que a aplicação deveria ter barrado.
- **Aceite.** Um teste com uma tabela e um trigger temporários (criados dentro da transação do teste) mostra o erro do trigger chegando ao cliente como 409 no formato padrão, e o log de indício de bug sendo gravado.
- **Nota.** Esta issue alimenta diretamente o CLAUDE.md (etapa 4): os padrões fixados aqui viram regras escritas.

### M1 — Usuários e autenticação

#### I04 — Usuários e primeiro administrador
`auth` `banco` · **M** · depende de: I03
- **Objetivo.** Tabela de usuários, hash de senha e criação do primeiro administrador.
- **Referências.** ADR-006 (decisões 1, 3, 6); D20; RNF05.
- **Inclui.** Migration de `usuario` (nome, e-mail único sem diferenciar maiúsculas, papel global, ativo, hash Argon2id, indicador de senha provisória); interface `ProvedorAutenticacao` com o provedor "senha local"; `make criar-admin` (linha de comando, senha provisória).
- **Aceite.** A senha nunca é gravada em claro (teste lê a linha no banco); o hash é Argon2id e verifica a senha correta e recusa a errada; `make criar-admin` cria um administrador com senha provisória.

#### I05 — Login, sessões e logout
`auth` `banco` `api` · **M** · depende de: I04
- **Objetivo.** Autenticação por token opaco revogável.
- **Referências.** ADR-006 (decisão 2); RNF02.
- **Inclui.** Tabela de sessões (só o hash do token; validade configurável, 12 h, renovada a cada uso); `POST /auth/login`, `POST /auth/logout`; dependência que identifica o usuário atual; trigger que revoga as sessões quando o usuário é desativado ou troca a senha; **teste que percorre todas as rotas da aplicação** e exige 401 sem token (exceto `/saude` e login).
- **Aceite.** Token expirado → 401; uso renova a validade; logout revoga; desativar o usuário direto no banco revoga as sessões dele (teste por SQL); o token não aparece no banco.
- **Nota.** O teste de "todas as rotas" protege o projeto de o agente esquecer a autenticação numa rota nova. Ele passa a valer para todas as issues seguintes.

#### I06 — Política de senhas e troca obrigatória
`auth` `api` · **P** · depende de: I05
- **Objetivo.** Senhas fortes e troca da senha provisória no primeiro acesso.
- **Referências.** ADR-006 (decisões 3 e 4); suposição B11; NIST SP 800-63B-4.
- **Inclui.** `POST /auth/trocar-senha`; mínimo de 12 caracteres, espaços permitidos, sem regras de composição; recusa de senhas comuns; enquanto a senha for provisória, toda rota exceto trocar senha e logout responde 403 com mensagem clara.
- **Aceite.** Senha de 11 caracteres recusada; frase com espaços aceita; senha da lista de comuns recusada; trocar a senha revoga as outras sessões do usuário.

#### I07 — Bloqueio por tentativas de login
`auth` `banco` · **P** · depende de: I05
- **Objetivo.** Proteção contra tentativa e erro.
- **Referências.** ADR-006 (decisão 5).
- **Inclui.** Registro das tentativas; 5 erros seguidos bloqueiam a conta por 15 minutos; relógio injetável nos testes.
- **Aceite.** 5 erros → bloqueio, mesmo com a senha certa na 6ª tentativa; após 15 min, login volta a funcionar; um acerto zera a contagem; a resposta a e-mail inexistente é igual à de senha errada (não revela se a conta existe).

#### I08 — Gerenciar usuários (UC04)
`auth` `admin` `api` · **M** · depende de: I06
- **Objetivo.** O administrador gerencia usuários pela API.
- **Referências.** UC04; ADR-006 (decisão 3); D20; suposições B2, B3.
- **Inclui.** Criar (com senha provisória), listar, consultar, desativar, reativar, atribuir papel, redefinir senha provisória ("esqueci minha senha"); verificação de papel reutilizável pelas rotas seguintes.
- **Aceite.** Professor e monitor recebem 403 em todas essas rotas; desativar revoga as sessões na hora; redefinir a senha obriga nova troca no próximo login; o último administrador ativo não pode ser desativado nem rebaixado (B3).

### M2 — Grupos e cadastros do administrador

#### I09 — Gerenciar grupos (UC05)
`admin` `banco` `api` · **M** · depende de: I08
- **Referências.** UC05; D12, D21; S3; suposição B2.
- **Inclui.** Grupos e membros; grupo "geral" criado por migration; criar, editar, listar grupos; incluir e remover membros.
- **Aceite.** UC05: "instalação nova tem o grupo geral". O critério "impede excluir grupo dono de questões ou listas" é **completado na I13 e na I24**, quando essas tabelas existirem.

#### I10 — Gerenciar temas (UC01)
`admin` `api` · **P** · depende de: I05
- **Objetivo.** Primeiro cadastro simples; **estabelece o padrão** que a I11 vai repetir.
- **Referências.** UC01; D4, D25; RN02.
- **Inclui.** Criar, editar, listar, desativar, reativar; listagem de opções só com ativos.
- **Aceite.** UC01: "tema desativado não aparece como opção". O critério "impede excluir tema associado a questões e oferece desativar" é **completado na I13**.

#### I11 — Gerenciar tipos de resposta (UC02)
`admin` `api` · **P** · depende de: I10
- **Objetivo.** Repetir o padrão da I10 para os tipos de resposta.
- **Nota para o processo.** Esta issue é o primeiro teste de que o agente segue um padrão existente em vez de inventar outro. Na revisão, compare a I11 com a I10.

#### I12 — Gerenciar faixas de dificuldade (UC03)
`admin` `banco` `api` · **P** · depende de: I05
- **Referências.** UC03; RN04; D5, D24; S2; ADR-004 (EXCLUDE com `numrange`).
- **Inclui.** Criar, editar, listar, remover faixas; restrição EXCLUDE no banco; função que devolve o rótulo de uma dificuldade, ou "sem faixa".
- **Aceite.** UC03, todos. Teste por SQL: inserir faixa sobreposta direto no banco falha. Fronteira: o valor mínimo pertence à faixa e o máximo não (S2).

### M3 — Questões e ciclo de vida

#### I13 — Cadastrar e consultar questão (UC07)
`questoes` `banco` `api` · **M** · depende de: I09, I11
- **Referências.** UC07; RN05, RN10; D3, D7, D22; S4; ADR-002, ADR-004; suposição B1.
- **Inclui.** Tabelas da questão, questão–grupo, questão–tema e gabaritos de **texto** e **caso de teste** (imagem fica para a I19); referência à questão de origem com `ON DELETE SET NULL` (S8); restrição adiada "pelo menos um grupo"; `POST /questoes`; `GET /questoes/{id}` com visibilidade por grupo.
- **Não inclui.** Transições de estado, edição, anexos.
- **Aceite.** UC07, todos. Rascunho incompleto pode ser salvo (S4); só temas e tipos ativos são aceitos; questão de grupos alheios responde 404 (B1). **Completa** UC01/UC02 (excluir tema ou tipo em uso → 409, oferecendo desativar) e UC05 (excluir grupo dono de questões → 409).

#### I14 — Máquina de estados e auditoria (domínio + banco)
`questoes` `banco` `regra` · **M** · depende de: I13
- **Objetivo.** O ciclo de vida da seção 4 dos requisitos garantido nas duas camadas, sem nenhum endpoint novo.
- **Referências.** Requisitos seção 4; RN09, RN12; S7; ADR-004 (diretrizes 1, 4 e sub-decisão de auditoria).
- **Inclui.** Tabela de transições em Python (origem, destino, papéis) num único módulo; a mesma tabela no banco (origem, destino), usada por trigger; questão só nasce em rascunho; tabela de auditoria **sem chave estrangeira para a questão** (o registro sobrevive à remoção definitiva); trigger de auditoria que recusa a operação sem `app.usuario_id`.
- **Aceite.** Testes percorrem **todos os 25 pares** (origem, destino) nas duas camadas: os permitidos passam, os demais falham. Toda transição gera um registro de auditoria com usuário, data e estados.

#### I15 — Submeter e devolver questão (UC09, UC10)
`questoes` `api` · **P** · depende de: I14
- **Referências.** UC09, UC10; RN01, RN09; D10, D11, D34.
- **Inclui.** `POST /questoes/{id}/submeter` e `/devolver`; verificação de completude (enunciado, tipo de resposta, tema, dificuldade, pelo menos um gabarito) devolvendo **tudo** o que falta de uma vez.
- **Aceite.** UC09 e UC10, todos. Um teste por item obrigatório faltando, e um com vários faltando ao mesmo tempo.

#### I16 — Imutabilidade por estado (domínio + banco)
`questoes` `banco` `regra` · **M** · depende de: I14
- **Objetivo.** O que pode ser editado em cada estado, garantido nas duas camadas, sem endpoint novo.
- **Referências.** Requisitos seção 4 (tabela por estado); RN01, RN08, RN09; D29, D31, D39; S6.
- **Inclui.** Regras em Python e triggers em questão, gabaritos, questão–tema e questão–grupo.
- **Aceite.** Testes em matriz **estado × campo** nas duas camadas: enunciado, tipo e gabaritos só em rascunho; grupos editáveis em rascunho; tema em rascunho, submetida e utilizada; dificuldade em todos menos excluída; em excluída, nada (nem grupos). Fora do rascunho, a questão nunca fica sem tema nem sem dificuldade (RN01).

#### I17 — Editar questão e gabaritos (UC08)
`questoes` `api` · **M** · depende de: I16
- **Referências.** UC08; RN01, RN10; D1, D11, D39; suposição B14.
- **Inclui.** `PATCH /questoes/{id}`; incluir, editar, remover e reordenar gabaritos; temas; acrescentar e retirar grupos do rascunho.
- **Aceite.** UC08, todos, em matriz **estado × papel × autoria** (o monitor só edita as suas, e só em rascunho). Acrescentar ou retirar grupo de que o editor não participa é recusado; retirar o último grupo é recusado.

#### I18 — Armazenamento de arquivos e imagens no enunciado
`questoes` `anexos` `banco` `api` · **M** · depende de: I17
- **Referências.** ADR-005 (todas as diretrizes); D8; suposição B4.
- **Inclui.** Interface `ArmazenamentoArquivos` com implementação no PostgreSQL; arquivos identificados pelo SHA-256 (enviar a mesma imagem duas vezes guarda uma só); envio de imagem pela questão em rascunho (`POST /questoes/{id}/anexos`); convenção para o Markdown referenciar a imagem; `GET /anexos/{id}` com verificação de grupo.
- **Aceite.** Tipo validado pelos primeiros bytes (um PNG renomeado para `.jpg` é aceito como PNG; um SVG ou um texto renomeado para `.png` é recusado); arquivo acima do limite (5 MB, configurável) recusado; usuário fora dos grupos recebe 404; o enunciado só referencia anexos da própria questão.

#### I19 — Gabaritos de imagem
`questoes` `anexos` · **P** · depende de: I18
- **Referências.** RN05; D3; UC07 (gabaritos de tipos diferentes).
- **Aceite.** Questão com gabaritos de texto, caso de teste e imagem salva todos, na ordem.

#### I20 — Clonar questão (UC12)
`questoes` `api` · **P** · depende de: I19
- **Referências.** UC12; D14, D17, D39; S1, S9; ADR-005 (diretriz 2).
- **Aceite.** UC12, todos. O clone fica só nos grupos da original de que o usuário participa; os anexos do clone apontam para os mesmos arquivos (nenhum byte copiado); questão excluída não pode ser clonada (S9).

#### I21 — Excluir e restaurar: lixeira (UC13, UC14)
`questoes` `api` · **P** · depende de: I16
- **Referências.** UC13, UC14; RN03, RN09; D30, D31.
- **Inclui.** `POST /questoes/{id}/excluir` e `/restaurar`; `GET /lixeira` (excluídas dos meus grupos).
- **Aceite.** UC13 e UC14, todos.

#### I22 — Esvaziar lixeira (UC15)
`questoes` `admin` `banco` · **M** · depende de: I19, I21
- **Referências.** UC15; RN03, RN12; D32, D33; S8, S10; ADR-005 (diretriz 3).
- **Inclui.** Esvaziar tudo ou questões escolhidas; trigger que só permite apagar questões excluídas; remoção dos anexos que nenhuma outra questão ou gabarito usa; auditoria do esvaziamento.
- **Aceite.** UC15, todos. Teste por SQL: `DELETE` de questão em rascunho direto no banco falha; anexo compartilhado com outra questão sobrevive.

#### I23 — Buscar questões (UC16)
`questoes` `api` · **M** · depende de: I12, I21
- **Referências.** UC16; RN10; D38; ADR-002 (decisão 4: `psycopg.sql`); suposição B6.
- **Inclui.** `GET /questoes` com filtros combináveis (tema, faixa, intervalo de dificuldade, tipo, estado, texto livre, autor, grupo); paginação; texto livre combinando **busca textual em português** (sem acentos, com variações das palavras) e **busca por trecho exato** (código e nomes de variáveis), com índices adequados.
- **Aceite.** UC16, todos. "vetor" encontra "vetores"; "acao" encontra "ação"; `vet[i]` encontra o trecho exato. Teste com entrada maliciosa nos filtros de texto (tentativa de injeção de SQL) devolve resultado vazio e não erro.
- **Nota.** A solução provavelmente usa extensões do PostgreSQL (por exemplo, para ignorar acentos e para busca por trecho). Ativar uma extensão é decisão de arquitetura: o agente deve propor um **ADR-008** no próprio PR. Será o primeiro ADR nascido dentro do repositório.

### M4 — Listas

#### I24 — Listas e seus grupos (UC18, parte 1)
`listas` `banco` `api` · **M** · depende de: I13
- **Referências.** UC18; RN10, RN13; D21, D36; suposição B13.
- **Inclui.** Tabelas de lista e lista–grupo; criar, editar, listar, consultar e **apagar** listas; restrição adiada "pelo menos um grupo".
- **Aceite.** Lista em grupo de que o usuário não participa é recusada; visibilidade por grupo; lista vazia pode ser apagada por membro de um dos seus grupos. **Completa** UC05 (excluir grupo dono de listas → 409). O critério "lista com questões não pode ser apagada" é **completado na I25**.

#### I25 — Itens da lista e invariante RN11 (UC18, parte 2)
`listas` `banco` `regra` `api` · **M** · depende de: I15, I24
- **Referências.** UC18; RN07, RN11; D18, D19, D40; ADR-004 (diretrizes 2 e 3).
- **Inclui.** Itens (só a ordem; listas não têm pontuação, D40); adicionar, remover e reordenar; submetida vira utilizada **na mesma transação**; trigger "só submetida ou utilizada entra"; UNIQUE (questão, lista); *constraint trigger* adiado da RN11 para os caminhos 1 (adicionar questão) e 2 (adicionar grupo à lista); travamento `FOR UPDATE` em ordem fixa.
- **Aceite.** UC18, todos (inclusive: apagar lista com questões → 409, também por SQL direto no banco). Testes por SQL: inserir item com questão em rascunho falha; violar a RN11 pelos caminhos 1 e 2 falha no commit.

#### I34 — Consultar uso de uma questão (UC21)
`questoes` `listas` `api` · **P** · depende de: I25
- **Objetivo.** Saber onde cada questão já foi usada, como promete a visão.
- **Referências.** UC21; RN10; D19, D35.
- **Inclui.** `GET /questoes/{id}/uso`: listas que o usuário enxerga (título, autor, data, grupos) e o total de listas que contêm a questão.
- **Aceite.** UC21, todos. Lista de grupo alheio entra só na contagem; nenhum dado dela (nem o título) aparece na resposta.

#### I26 — Arquivar e desarquivar (UC11)
`questoes` `api` · **P** · depende de: I25
- **Referências.** UC11; D23, D27, D28; S5.
- **Nota.** Vem só agora porque é a primeira vez que existem questões utilizadas de verdade.
- **Aceite.** UC11, todos, exceto "continua nas novas exportações", que é **completado na I30**.

#### I27 — Compartilhar questão entre grupos (UC17)
`questoes` `listas` `regra` `api` · **M** · depende de: I25
- **Referências.** UC17; RN10, RN11; D26, D31.
- **Inclui.** Incluir e retirar questão de grupo; RN11 pelo caminho 3 (retirar questão de um grupo) no banco.
- **Aceite.** UC17, todos. Teste por SQL: retirar direto no banco uma questão de um grupo de lista que a contém falha no commit.

#### I28 — Concorrência da RN11
`listas` `banco` `teste` · **M** · depende de: I27
- **Objetivo.** Mostrar que duas transações simultâneas não conseguem, juntas, violar a RN11.
- **Referências.** ADR-004 (diretriz 3).
- **Inclui.** Revisão do travamento nos três caminhos; teste com duas conexões reais em paralelo (por exemplo, uma adiciona a questão à lista enquanto a outra a retira do grupo).
- **Aceite.** Em todas as combinações testadas, uma das transações é bloqueada ou falha, e o banco termina sem violação. Nenhum deadlock.

#### I29 — Montagem automática de listas (UC19)
`listas` `api` · **M** · depende de: I23, I25
- **Referências.** UC19; RN06, RN07; D37, D41; suposição B8.
- **Inclui.** Rota de **sugestão** (sem efeito colateral) com critérios por tema, faixa e quantidade, com a opção "só nunca utilizadas"; relatório de déficit por critério junto com a sugestão parcial. A confirmação usa a operação de adicionar itens da I25 (aceitando várias questões de uma vez). A escolha entre as candidatas fica atrás de uma interface (estratégia de seleção); a v1 implementa só a escolha ao acaso (B8).
- **Aceite.** UC19, todos. Depois de uma sugestão, nenhuma lista mudou e nenhuma questão mudou de estado (verificado no banco). Questões arquivadas, em rascunho ou excluídas nunca são sugeridas.
- **Nota.** Montagens que equilibram a dificuldade (por exemplo, dificuldade média ou distribuição desejada), especialmente com o ELO, são evolução futura (D41). A interface de seleção existe para que elas possam entrar depois sem reescrever a montagem; **não** implementar nenhuma delas agora.

### M5 — Exportação

#### I30 — Exportação LaTeX (UC20, parte 1)
`exportacao` `infra` · **M** · depende de: I19, I25
- **Referências.** UC20; D9; S5; ADR-007 (fluxo e diretrizes 1, 2, 4, 5).
- **Inclui.** Interface `Exportador`; montagem do Markdown da lista em Python, com as questões numeradas e **sem pontuação** (D40 — o fluxo do ADR-007 citava a pontuação, detalhe que deixou de existir); gabaritos só se pedidos; template LaTeX padrão para pdfLaTeX, com a lista de variáveis documentada; Pandoc com `raw_tex` e `raw_html` desligados; `.zip` com `.tex` e imagens; Pandoc e pdfLaTeX no CI.
- **Aceite.** UC20, critérios de LaTeX. O CI compila com pdfLaTeX listas de exemplo com código, imagens, acentos e fórmulas, com e sem gabarito. Um enunciado com `\input{/etc/passwd}` sai como texto. **Completa** UC11 (arquivada continua nas novas exportações das listas antigas).

#### I31 — Exportação DOCX (UC20, parte 2)
`exportacao` · **P** · depende de: I30
- **Referências.** UC20; ADR-007 (decisão 3).
- **Inclui.** Documento de referência DOCX padrão.
- **Aceite.** UC20, critérios de DOCX: o arquivo abre e é lido por biblioteca Python; nenhum texto de gabarito aparece na versão sem gabarito; imagens embutidas; código com estilo de código.

#### I32 — Templates por upload (UC06)
`exportacao` `admin` `api` · **M** · depende de: I31
- **Referências.** UC06; D15; ADR-005 (diretriz 7), ADR-007 (diretriz 3); suposição B9.
- **Inclui.** Envio de templates pelo administrador; validação (LaTeX com `$body$`; DOCX válido; geração de uma lista de exemplo); escolha do template na exportação; desativação.
- **Aceite.** UC06, todos. Template LaTeX que não compila é recusado no envio.

### M6 — Fechamento da v1

#### I33 — Dados de exemplo e teste de ponta a ponta
`infra` `teste` · **M** · depende de: todas
- **Inclui.** `make seed` com usuários, grupos, temas e questões de exemplo de AED1; um teste que percorre o ciclo inteiro pela API: cadastrar → submeter → montar lista → exportar → arquivar → exportar de novo; roteiro de demonstração no README.
- **Aceite.** O teste de ponta a ponta passa no CI; um banco recém-criado com `make seed` permite repetir o roteiro à mão.

---

## 6. Definition of Ready (quando uma issue pode começar)

- Objetivo, "inclui" e "não inclui" estão claros.
- Critérios de aceite verificáveis estão escritos ou citados.
- Todas as dependências estão com o PR aceito (merged).
- Não há pergunta em aberto que afete a issue.

## 7. Definition of Done (quando uma issue termina)

1. `make check` verde na máquina e no CI.
2. Cada critério de aceite citado tem pelo menos um teste, com o caso de uso no nome (ex.: `test_uc09_submeter_sem_tema_recusa`).
3. Regra que vive no banco tem também um teste que tenta violá-la **direto por SQL** e espera erro (ADR-004, diretriz 5).
4. Migrations aplicam do zero, o `down` funciona e o `schema.sql` está atualizado.
5. SQL só na camada de repositório; consultas dinâmicas só com `psycopg.sql` e parâmetros (ADR-002).
6. Toda escrita define `app.usuario_id`; toda rota nova é coberta pelo teste de autenticação da I05.
7. Rotas novas documentadas no OpenAPI (resumo e códigos de erro).
8. O PR cita a issue, lista os critérios cobertos e as decisões tomadas no caminho.
9. Se surgiu uma decisão nova: novo ADR ou nova versão dos requisitos.
10. Revisado e aprovado pelo professor.

## 8. Rastreabilidade: casos de uso → issues

| UC | Issues | UC | Issues |
|---|---|---|---|
| UC01 | I10, I13 | UC11 | I26, I30 |
| UC02 | I11, I13 | UC12 | I20 |
| UC03 | I12 | UC13 | I21 |
| UC04 | I04–I08 | UC14 | I21 |
| UC05 | I09, I13, I24 | UC15 | I22 |
| UC06 | I32 | UC16 | I23 |
| UC07 | I13, I19 | UC17 | I27, I28 |
| UC08 | I16, I17 | UC18 | I24, I25, I28 |
| UC09 | I14, I15 | UC19 | I29 |
| UC10 | I14, I15 | UC20 | I30, I31 |
|  |  | UC21 | I34 |

Todos os 21 casos de uso e as 13 regras de negócio estão cobertos. RNF01–RNF03 ficam em I01–I03; RNF04 está na Definition of Done; RNF05 na I04; RNF06 na I13 (dificuldade como `float`, sem campo extra).

---

## 9. Perguntas

As perguntas P1, P2, P3 e P6 mudaram os requisitos e geraram a **v1.4** (decisões D34–D39).

| # | Pergunta | Resposta do Prof. André (2026-12-06) |
|---|---|---|
| **P1** | O UC09 falava em "dados obrigatórios completos", mas a RN01 só listava tipo de resposta e tema. Exigir também enunciado, dificuldade e pelo menos um gabarito? | **Sim, os três** → D34, RN01 ampliada; I15, I16, I17 |
| **P2** | A visão prometia "saber onde cada questão já foi usada", mas nenhum caso de uso cobria isso. | **Criar o UC21** → D35; nova issue I34 |
| **P3** | Uma lista pode ser apagada? | **Só listas vazias** → D36, RN13; I24, I25 |
| **P4** | A montagem automática grava a lista ou sugere? | **Só sugere** → D37, RN06; I29 |
| **P5** | Texto livre: busca simples por trecho ou busca textual em português? | **As duas combinadas** → D38; I23 |
| **P6** | O clone mantém todos os grupos da original (UC12) ou só os de quem clonou (coerente com UC07 e D26)? | **Só os de quem clonou**; depois, na edição, o usuário acrescenta ou retira grupos → D39; I17, I20 |
| **P7** | O esqueleto e o CI (I01–I03) são feitos como issues, pelo Claude Code, ou montados à parte na etapa 5? | **Como issues** (2026-12-07): mais adequado ao aprendizado e mais próximo do que equipes organizadas fazem. A etapa 5 fica com o commit inicial dos documentos, a criação das issues e a proteção da branch |

## 10. Suposições do backlog

Confirmadas pelo Prof. André em 2026-12-07, com as mudanças indicadas em B7, B8 e B11.

| # | Suposição |
|---|---|
| **B1** | Questão ou lista fora dos grupos do usuário responde **404**, e não 403: o sistema não revela que ela existe |
| **B2** | Novo usuário **não** entra automaticamente no grupo "geral"; o administrador informa os grupos ao criá-lo |
| **B3** | O sistema impede desativar ou rebaixar o **último administrador ativo** |
| **B4** | Imagens são sempre enviadas **por uma questão em rascunho**; não existem anexos soltos, sem questão |
| **B5** | Erros: 401 sem autenticação, 403 sem permissão, 404 não encontrado ou invisível, 409 regra de negócio violada, 422 dados inválidos; corpo no formato Problem Details (RFC 9457) |
| **B6** | Buscas e listagens são **paginadas** (padrão de 50 itens, máximo de 200) |
| **B7** | ~~A pontuação de um item de lista é um decimal opcional~~ — **substituída por D40**: listas nunca têm pontuação; a nota não fica a cargo do sistema |
| **B8** | A montagem automática escolhe **ao acaso** entre as candidatas, aceitando uma semente opcional para repetir o resultado (útil nos testes). **Complemento do professor:** poderemos querer montagens que equilibrem a dificuldade, principalmente com o ELO — registrado como evolução futura (D41); a escolha fica atrás de uma interface (I29) |
| **B9** | Templates não são apagados, só **desativados**; os templates padrão não podem ser desativados |
| **B10** | Exportação **síncrona**: a resposta HTTP já traz o arquivo, sem fila de processamento |
| **B11** | A lista de senhas comuns é um arquivo no repositório, com as senhas mais comuns e termos do contexto (como "furg" e "aed1"). **Confirmada** depois de discutida: a recusa de senhas comuns já é decisão do ADR-006 (decisão 4) e exigência do NIST SP 800-63B; só interessam as entradas com 12 caracteres ou mais |
| **B12** | Ficam **fora** deste backlog: implantação e HTTPS (aguardam a decisão de onde o sistema vai rodar, em ADR futuro), front-end, gov.br, ELO, 2FA, recuperação por e-mail |
| **B13** | *(interpretação da resposta P3; virou S11 nos requisitos)* Uma lista vazia pode ser apagada por **qualquer membro de um dos seus grupos**, como na exclusão de rascunhos (D30) |
| **B14** | *(interpretação da resposta P6; virou S12 nos requisitos)* No rascunho, quem pode editar a questão (professor, ou monitor autor) pode acrescentar e retirar grupos, mas **só grupos dos quais participa**, e a questão nunca fica sem grupo |
