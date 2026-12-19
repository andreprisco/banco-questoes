# ADR-004 — Onde garantir as regras de negócio: máquina de estados e invariantes

- **Status:** Aceito
- **Data:** 2026-12-05
- **Decisor:** Prof. André Prisco Vargas
- **Relacionado a:** ADR-002 (SQL à mão), ADR-003 (testes com PostgreSQL real); requisitos v1.3 — seção 4 (ciclo de vida), RN03, RN04, RN07–RN12

## Contexto

O sistema tem regras que, se violadas, corrompem os dados de forma silenciosa:

- **Máquina de estados** da questão: 5 estados, transições permitidas e quem pode executá-las.
- **Imutabilidade por estado:** enunciado, tipo de resposta e gabaritos só mudam em rascunho; em "excluída" nada muda; em "arquivada" só a dificuldade.
- **Entrada em listas:** só questões submetidas ou utilizadas; ao entrar, a submetida vira utilizada (na mesma transação).
- **Invariante RN11:** uma lista só pertence ao grupo G se todas as suas questões pertencem a G. Pode ser violada por **três caminhos diferentes**: adicionar questão à lista, adicionar grupo à lista ou retirar questão de um grupo.
- **Faixas de dificuldade** que não se sobrepõem (RN04).
- **Auditoria** de toda transição de estado (RN12).

A pergunta é **onde** essas regras vivem: no código Python, no banco de dados ou nos dois.

Três fatos pesam na decisão:
1. O ADR-002 escolheu SQL à mão, o que dá acesso direto a todos os recursos do PostgreSQL.
2. O professor tem ampla experiência com PostgreSQL e revisa SQL e PL/pgSQL com segurança.
3. Regras que atravessam várias linhas e tabelas (como a RN11) são vulneráveis a **condições de corrida**: duas transações simultâneas podem, cada uma, verificar que está tudo certo, e juntas violarem a regra.

## Opções consideradas

### Opção A — Só na aplicação (camada de domínio em Python)
- ✔ Um só lugar para ler as regras; mensagens de erro amigáveis; testes rápidos.
- ✘ Qualquer escrita que não passe pela aplicação (script de manutenção, SQL manual, um método de repositório com bug escrito pelo agente) pode violar as regras sem que ninguém perceba.
- ✘ Proteção contra corridas depende de cada desenvolvedor (ou agente) lembrar de travar as linhas certas em todos os caminhos.

### Opção B — Só no banco (constraints e triggers)
- ✔ Garantia absoluta: nenhum caminho de escrita escapa.
- ✘ O banco não sabe **quem** é o usuário: permissões por papel (só professor submete) ficam difíceis ou artificiais.
- ✘ Mensagens de erro pobres para a API; toda a lógica de negócio em PL/pgSQL; orquestração (ex.: "adicionar à lista e mudar o estado") escondida em triggers, menos visível na revisão do código Python.

### Opção C — Em camadas: aplicação como primeira linha, banco como garantia final ✅
- **A aplicação** valida tudo antes de escrever: permissões, transições, mensagens claras, orquestração explícita.
- **O banco** garante as regras estruturais que **nunca** podem ser violadas, qualquer que seja o caminho de escrita.
- ✔ Defesa em profundidade: um bug do agente na camada Python é barrado pelo banco.
- ✔ Aproveita o ponto forte do professor.
- ✘ Algumas regras ficam escritas em dois lugares, com risco de divergência. Mitigação: os mesmos critérios de aceite são testados **pela API** e **direto no banco** (testes que tentam violar a regra por SQL e esperam erro).

### Opção descartada — Row Level Security (RLS) para a visibilidade por grupo
O PostgreSQL poderia filtrar automaticamente as questões que cada usuário vê. Descartado na v1: exige repassar o usuário a cada conexão, complica testes e depuração, e a regra de visibilidade é simples de aplicar na camada de repositório. Pode ser reavaliado num ADR futuro.

## Distribuição das regras

| Regra | Aplicação (Python) | Banco (PostgreSQL) |
|---|:-:|:-:|
| Permissões por papel e por grupo (quem pode fazer o quê) | ✔ | — |
| Estado é um dos 5 valores válidos | ✔ | ✔ tipo ENUM ou CHECK |
| Só transições de estado permitidas | ✔ | ✔ trigger |
| Imutabilidade de campos por estado | ✔ | ✔ trigger (questão e gabaritos) |
| Só submetida/utilizada entra em lista | ✔ | ✔ trigger em `item_lista` |
| Submetida → utilizada ao entrar em lista | ✔ explícito, na mesma transação | — (o banco só recusa estados inválidos) |
| Invariante RN11 | ✔ | ✔ *constraint trigger* adiada para o commit |
| Questão em pelo menos um grupo; lista em pelo menos um grupo | ✔ | ✔ *constraint trigger* adiada |
| Questão não repetida na mesma lista | ✔ | ✔ UNIQUE |
| Faixas não se sobrepõem | ✔ | ✔ EXCLUDE com `numrange` (índice GiST) |
| Auditoria de transições e esvaziamento da lixeira | — | ✔ trigger (ver sub-decisão) |

## Diretrizes de implementação

1. **Máquina de estados como dado, não como `if`s.** Em Python, uma tabela de transições (estado de origem, estado de destino, papéis autorizados) num único módulo de domínio. No banco, a mesma tabela de transições permitidas é usada pelo trigger. Os testes percorrem a tabela inteira: cada par (origem, destino) permitido deve passar, e cada par não listado deve falhar.
2. **Constraint triggers adiados (`DEFERRABLE INITIALLY DEFERRED`)** para regras que, numa mesma transação, ficam temporariamente "quebradas", como criar uma lista e depois associar grupos e questões. A verificação acontece no commit.
3. **Concorrência:** operações que afetam a RN11 travam as linhas envolvidas (`SELECT ... FOR UPDATE` na lista e nas questões, sempre na mesma ordem para evitar deadlock). Haverá ao menos um teste de concorrência para a RN11.
4. **Erros do banco:** os triggers usam códigos de erro próprios (`RAISE ... USING ERRCODE`). A aplicação traduz esses códigos para respostas HTTP (409 Conflict). Se o banco barrar algo que a aplicação deveria ter barrado antes, isso é registrado em log como **indício de bug**.
5. **Regra no CLAUDE.md:** toda regra de negócio nova precisa indicar em qual camada (ou camadas) vive, e ter teste em cada uma.

## Sub-decisão — auditoria (RN12)

| Opção | Prós | Contras |
|---|---|---|
| **Aplicação grava a auditoria** | Simples; o usuário está à mão | Basta um caminho esquecer de gravar para a auditoria ficar incompleta |
| **Trigger grava a auditoria** ✅ | Impossível mudar o estado sem registrar | O banco precisa saber quem é o usuário: a aplicação faz `SET LOCAL app.usuario_id = ...` no início de cada transação, e o trigger lê esse valor. Se o valor não estiver definido, o trigger recusa a operação |

Recomendação: **trigger**, com o usuário passado por `SET LOCAL`.

## Recomendação de Claude

**Opção C**, com a distribuição de regras e as diretrizes acima, e auditoria por trigger.

## Decisão

Aceita pelo Prof. André em 2026-12-05, integralmente:

1. **Opção C — regras em camadas.** A aplicação é a primeira linha (permissões, transições, mensagens, orquestração); o banco é a garantia final das regras estruturais.
2. **Distribuição das regras** conforme a tabela "Distribuição das regras".
3. **Diretrizes de implementação** 1 a 5, conforme descritas.
4. **Auditoria por trigger**, com o usuário informado pela aplicação via `SET LOCAL app.usuario_id` em toda transação de escrita; sem esse valor, o trigger recusa a operação.
5. **Row Level Security** fica fora da v1.

## Consequências

**Positivas**
- Nenhum caminho de escrita (aplicação, script, SQL manual) consegue corromper estados ou violar a RN11.
- Bugs do agente na camada Python são barrados pelo banco e aparecem nos testes e nos logs.
- Faixas sobrepostas são impossíveis por construção (EXCLUDE).
- Auditoria completa por construção.

**Negativas / custos**
- Regras duplicadas em Python e PL/pgSQL: mais código e mais testes.
- Triggers são menos visíveis que código Python: precisam de documentação no próprio arquivo de migration e menção no CLAUDE.md.
- A aplicação precisa definir `app.usuario_id` em toda transação que escreve.
