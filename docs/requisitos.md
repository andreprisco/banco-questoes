# Banco de Questões AED1 — Visão, Requisitos e Modelo de Domínio

> **Versão:** 1.5 · **Data:** 2026-12-07 · **Status:** linha de base para o design. Mudanças a partir daqui geram nova versão (1.6, 1.7…) com registro no histórico.
> Destino final: pasta `docs/` do repositório.

### Histórico de versões
| Versão | Data | Mudança |
|---|---|---|
| 0.1 | 2026-12-04 | Rascunho inicial |
| 0.2 | 2026-12-04 | Decisões D1–D9; removidas questões objetivas; versionamento, dificuldade numérica com faixas, anexos e templates |
| 0.3 | 2026-12-05 | Decisões D10–D15: ciclo de vida da questão, grupos de usuários, clonagem, upload de templates; "conteúdo" (tópico) renomeado para Tema |
| 0.4 | 2026-12-05 | Decisões D16–D25: versionamento eliminado; estado arquivada; vários grupos com invariante; papel global; monitor monta listas; faixas definidas pelo administrador |
| 1.0 | 2026-12-05 | Decisões D26–D30: compartilhamento entre grupos, arquivamento só de utilizadas e reversível, dificuldade editável em arquivadas, exclusão de rascunhos. Sem questões em aberto |
| 1.1 | 2026-12-05 | Decisões D31–D33: **lixeira** (exclusão reversível de rascunhos, novo estado "excluída"); restauração por qualquer membro do grupo; esvaziamento só manual, pelo administrador |
| 1.2 | 2026-12-05 | Suposições S1–S10 confirmadas pelo Prof. André; documento sem suposições pendentes |
| 1.3 | 2026-12-05 | RNF03 ajustado: deixa de citar o Alembic (detalhe de implementação); a forma das migrations é decidida no ADR-002 |
| 1.4 | 2026-12-06 | Decisões D34–D39, surgidas na quebra em backlog: submissão exige enunciado, dificuldade e gabarito (RN01); **UC21 — Consultar uso de uma questão**; só listas vazias podem ser apagadas (RN13); montagem automática só sugere; busca textual combinada com busca por trecho; clone fica só nos grupos de quem clonou; grupos editáveis no rascunho. Correção: a RN08 dizia que a dificuldade é editável "em todos os estados", contradizendo a seção 4 (bloqueada em excluída); agora diz "exceto excluída" |
| 1.5 | 2026-12-07 | Decisões D40–D41, surgidas na revisão das suposições do backlog: listas **não têm pontuação** (a nota fica fora do sistema); montagem que equilibra a dificuldade registrada como evolução futura. Suposições S11–S12 confirmadas (quem apaga lista vazia; grupos editáveis no rascunho). Sem questões em aberto |

---

## 1. Visão

Um sistema para que professores e monitores de AED1 **cadastrem, classifiquem, revisem, busquem e reaproveitem questões discursivas**, **montem listas e provas** e **saibam onde cada questão já foi usada**, exportando o resultado em LaTeX ou DOCX a partir de templates. Cada questão passa por um ciclo de vida que garante que nada entra numa lista sem a aprovação de um professor, e que questões inadequadas possam ser tiradas de circulação sem apagar o histórico.

## 2. Escopo

**Dentro da v1**
- Cadastro de questões discursivas, com enunciado (texto, código, imagens) e gabaritos-modelo
- Ciclo de vida da questão: rascunho → submetida → utilizada ⇄ arquivada; rascunho ⇄ excluída (lixeira)
- Clonagem de questões; lixeira para rascunhos excluídos
- Grupos de usuários; questões e listas podem pertencer a vários grupos
- Classificação por tema e dificuldade numérica (com faixas nomeadas)
- Busca (textual e por trecho) e filtros
- Montagem de listas: manual, e automática por **sugestão** a partir de critérios
- Consulta do uso de uma questão (em quais listas ela aparece)
- Exportação em LaTeX e DOCX a partir de templates (enviados por upload), com ou sem gabarito
- Administração de temas, tipos de resposta, faixas de dificuldade, templates, usuários e grupos
- API REST (backend primeiro)

**Fora da v1**
- Questões objetivas (múltipla escolha, escolha única) — **não existirão no sistema** (D7)
- Versionamento de questões — substituído pelo ciclo de vida + clonagem (D17)
- Controle de aplicação de listas (o sistema não sabe se uma lista foi de fato aplicada) (D19)
- Execução automática de casos de teste (os casos são **guardados**, mas não executados)
- Correção automática de respostas de alunos
- Cálculo automático de dificuldade (ex.: ELO) — **evolução futura**; a v1 deixa o modelo preparado
- Pontuação ou nota das questões nas listas — **não existirá no sistema**; a avaliação fica a cargo do professor, fora do sistema (D40)
- Montagem automática que **equilibra a dificuldade** (ex.: dificuldade média ou distribuição desejada), especialmente com o ELO — **evolução futura** (D41)
- Qualquer agente LLM
- Front-end (será decidido depois de a API estar estável; candidato: Flutter)

## 3. Glossário

| Termo | Significado |
|---|---|
| **Questão** | Exercício discursivo: enunciado, tipo de resposta, gabaritos, temas, dificuldade, estado e grupos |
| **Enunciado** | Texto da questão (Markdown com código e imagens). Nas conversas, "conteúdo da questão" |
| **Estado** | Fase do ciclo de vida: **rascunho**, **submetida**, **utilizada**, **arquivada** ou **excluída** |
| **Excluir** | Mover um rascunho para a **lixeira** (estado excluída). É reversível |
| **Lixeira** | Conjunto das questões no estado excluída. Visível aos membros dos grupos da questão |
| **Restaurar** | Devolver uma questão da lixeira ao estado rascunho |
| **Esvaziar lixeira** | Remoção definitiva de questões excluídas. Só o administrador, sempre manualmente |
| **Submeter** | Ato do professor que valida uma questão em rascunho e a libera para listas |
| **Arquivar** | Ato do professor que tira de circulação uma questão utilizada: ela continua visível nas listas antigas, mas não entra em listas novas |
| **Desarquivar** | Ato do professor que devolve uma questão arquivada ao estado utilizada |
| **Clonar** | Criar uma nova questão idêntica a outra, no estado rascunho, nos grupos da original de que o usuário participa |
| **Tipo de resposta** | Forma da resposta discursiva esperada: texto, código Python, pseudocódigo, fluxograma/imagem… Cadastro do administrador |
| **Gabarito** | Resposta-**modelo** de referência: texto, imagem ou caso de teste. Nunca é uma resposta objetiva |
| **Caso de teste** | Par entrada / saída esperada, usado como gabarito de questões de código |
| **Tema** | Tópico da ementa de AED1 (lista plana). Cadastro do administrador |
| **Dificuldade** | Valor numérico (ponto flutuante) de uma questão |
| **Faixa de dificuldade** | Intervalo nomeado de dificuldade, definido pelo administrador (ex.: "fácil" = 800 a 1000) |
| **Grupo** | Conjunto de usuários. Questões e listas pertencem a um ou mais grupos. Grupo pode ter um só usuário. Instalação simples: grupo "geral" com todos |
| **Anexo** | Arquivo (imagem) usado em enunciado ou gabarito |
| **Template** | Modelo de documento (LaTeX ou DOCX) usado na exportação, enviado pelo administrador |
| **Lista** | Conjunto ordenado de questões (lista de exercícios, prova, trabalho), sem pontuação (D40). Só pode ser apagada se estiver vazia |
| **Uso (de uma questão)** | Conjunto das listas que contêm a questão |
| **Sugestão (de lista)** | Resultado da montagem automática: questões propostas para uma lista, sem gravar nada |

## 4. Ciclo de vida da questão

```mermaid
stateDiagram-v2
    [*] --> Rascunho : cadastrar / clonar
    Rascunho --> Excluida : excluir (membro do grupo)
    Excluida --> Rascunho : restaurar (membro do grupo)
    Excluida --> [*] : esvaziar lixeira (administrador)
    Rascunho --> Submetida : submeter (professor)
    Submetida --> Rascunho : devolver (professor)
    Submetida --> Utilizada : entrar em uma lista (automático)
    Utilizada --> Arquivada : arquivar (professor)
    Arquivada --> Utilizada : desarquivar (professor)
```

| Estado | Enunciado, tipo de resposta, gabaritos | Tema | Dificuldade | Entra em lista nova? | Transições possíveis |
|---|---|---|---|---|---|
| **Rascunho** | editáveis | editável | editável | **nunca** | → Submetida (professor); → Excluída (membro do grupo) |
| **Submetida** | bloqueados | editável | editável | sim | → Rascunho (professor); → Utilizada (ao entrar numa lista) |
| **Utilizada** | bloqueados | editável | editável | sim | → Arquivada (professor) |
| **Arquivada** | bloqueados | bloqueado | editável (D29) | **não** | → Utilizada (professor) |
| **Excluída** | bloqueados | bloqueado | bloqueado | **não** | → Rascunho (membro do grupo); remoção definitiva (administrador) |

- Na questão excluída **nada** pode ser editado — nem enunciado, gabaritos, tema, dificuldade, nem os **grupos** (D31).
- Na questão em rascunho, os **grupos** são editáveis junto com os demais campos, sempre entre grupos de que o editor participa (D39). Fora do rascunho, mudar os grupos de uma questão é **compartilhar** (UC17).
- Fora do rascunho, tema e dificuldade continuam sujeitos à RN01: podem ser alterados, mas a questão nunca fica sem tema nem sem dificuldade.
- Uma questão que entra numa lista vira **utilizada** e nunca volta a submetida ou rascunho, **mesmo que seja removida da lista** (D19).
- Uma questão submetida que se mostre inadequada **não é arquivada**: volta ao rascunho e é corrigida (D27).
- Para "alterar" o enunciado ou o gabarito de uma questão utilizada ou arquivada: **clonar** e editar o clone.
- Não há estado final: arquivada pode voltar a utilizada.

## 5. Atores, grupos e permissões

O **papel** (administrador, professor, monitor) é **global** (D20). O acesso às questões e listas é por **grupo**: um usuário vê questões e listas que pertencem a pelo menos um grupo do qual ele participa (D21). Rascunhos são visíveis para todo o grupo (D22). Pressupõe-se confiança entre membros de um mesmo grupo (D30).

| Ação | Administrador | Professor | Monitor |
|---|:-:|:-:|:-:|
| Gerenciar temas, tipos de resposta, faixas, templates | ✔ | | |
| Gerenciar usuários e grupos | ✔ | | |
| Pesquisar questões (dos seus grupos) | ✔ | ✔ | ✔ |
| Consultar o uso de uma questão (UC21) | ✔ | ✔ | ✔ |
| Ver gabaritos | ✔ | ✔ | ✔ |
| Cadastrar questão (nasce em rascunho) | ✔ | ✔ | ✔ |
| Editar questão em rascunho, inclusive seus grupos (D39) | ✔ | ✔ | ✔ só as **suas** |
| Excluir rascunho (mover para a lixeira) | ✔ | ✔ | ✔ qualquer um do grupo (D30) |
| Restaurar da lixeira | ✔ | ✔ | ✔ qualquer um do grupo (D31) |
| Esvaziar lixeira (remoção definitiva) | ✔ | ✘ | ✘ (D32) |
| Editar tema/dificuldade fora do rascunho | ✔ | ✔ | ✘ |
| Submeter / devolver ao rascunho | ✔ | ✔ | ✘ |
| Arquivar / desarquivar | ✔ | ✔ | ✘ |
| Clonar questão | ✔ | ✔ | ✔ |
| Compartilhar questão com outro grupo / retirá-la de um grupo | ✔ | ✔ se participa **de ambos** os grupos (D26) | ✘ |
| Montar listas e exportar (só com questões submetidas ou utilizadas) | ✔ | ✔ | ✔ (D18) |
| Apagar lista vazia (D36) | ✔ | ✔ | ✔ |

O monitor, ao incluir uma questão submetida numa lista, provoca indiretamente a transição para utilizada. Isso é aceito (D18).

## 6. Casos de uso

Formato dos critérios de aceite: **Dado / Quando / Então**. Esses critérios virarão testes automatizados.

### Administração

**UC01 — Gerenciar temas (Administrador).** Criar, editar e desativar temas (lista plana).
- Dado um tema associado a questões, quando o administrador tenta excluí-lo, então o sistema impede e oferece **desativar**.
- Dado um tema desativado, quando alguém cadastra ou edita uma questão, então esse tema não aparece como opção.

**UC02 — Gerenciar tipos de resposta (Administrador).** Mesmas regras do UC01.

**UC03 — Gerenciar faixas de dificuldade (Administrador).** Rótulo, valor mínimo, valor máximo. O sistema não traz faixas pré-definidas (D24).
- Dada uma nova faixa que se sobrepõe a uma existente, quando o administrador salva, então o sistema recusa.
- Dada uma dificuldade numérica, então o sistema exibe o rótulo da faixa que a contém, ou "sem faixa".
- Cada faixa inclui o mínimo e exclui o máximo.

**UC04 — Gerenciar usuários (Administrador).** Cadastrar, desativar, atribuir papel global.

**UC05 — Gerenciar grupos (Administrador).** Criar grupos, incluir e remover membros.
- Dado um grupo que é dono de questões ou listas, quando o administrador tenta excluí-lo, então o sistema impede.
- Dada uma instalação nova, então existe o grupo "geral".

**UC06 — Gerenciar templates (Administrador).** Upload de templates LaTeX ou DOCX.
- Dado um arquivo enviado com formato inválido, então o sistema recusa.
- Dado um template válido enviado, então ele aparece como opção na exportação do formato correspondente.

### Questões

**UC07 — Cadastrar questão (Professor, Monitor).** Enunciado, tipo de resposta, dificuldade, temas, gabaritos-modelo, um ou mais grupos.
- Dada uma questão cadastrada, então ela nasce em **rascunho**, com autor e data registrados.
- Dado um grupo do qual o usuário não participa, quando ele tenta cadastrar a questão nesse grupo, então o sistema recusa.
- Dada uma questão com vários gabaritos de tipos diferentes, então todos são salvos e ordenados.

**UC08 — Editar questão.**
- Dada uma questão em **rascunho**, então todos os campos podem ser editados (pelo professor, ou pelo monitor se for o autor).
- Dada uma questão em **rascunho**, quando o editor acrescenta ou retira grupos, então a alteração é aceita se ele participa de todos os grupos acrescentados e retirados e se a questão continua com pelo menos um grupo; caso contrário, o sistema recusa (D39).
- Dada uma questão **fora do rascunho**, quando alguém tenta editar enunciado, tipo de resposta ou gabaritos, então o sistema recusa.
- Dada uma questão **submetida ou utilizada**, quando um professor edita tema ou dificuldade, então a alteração é aceita.
- Dada uma questão **fora do rascunho**, quando alguém tenta deixá-la sem tema ou sem dificuldade, então o sistema recusa (RN01).
- Dada uma questão **arquivada**, quando um professor edita a dificuldade, então a alteração é aceita; quando tenta editar o tema, então o sistema recusa.
- Dado um monitor, quando ele tenta editar questão de outro autor, ou qualquer questão fora do rascunho, então o sistema recusa.

**UC09 — Submeter questão (Professor).**
- Dada uma questão em rascunho com dados obrigatórios completos (RN01), quando o professor submete, então ela passa a **submetida**.
- Dada uma questão em rascunho sem enunciado, sem tipo de resposta, sem tema, sem dificuldade ou sem gabarito, quando o professor submete, então o sistema recusa e indica **tudo** o que falta (o rascunho pode ser salvo incompleto, mas não submetido) (D34).
- Dado um monitor, quando tenta submeter, então o sistema recusa.

**UC10 — Devolver questão ao rascunho (Professor).**
- Dada uma questão submetida, quando o professor a devolve, então ela volta a **rascunho**.
- Dada uma questão utilizada ou arquivada, quando alguém tenta devolvê-la, então o sistema recusa.

**UC11 — Arquivar e desarquivar questão (Professor).**
- Dada uma questão utilizada, quando o professor a arquiva, então ela passa a **arquivada**.
- Dada uma questão em rascunho ou submetida, quando alguém tenta arquivá-la, então o sistema recusa (D27).
- Dada uma questão arquivada, quando o professor a desarquiva, então ela volta a **utilizada** (D28).
- Dada uma questão arquivada, então ela continua aparecendo nas listas que já a contêm, inclusive em novas exportações dessas listas.
- Dada uma questão arquivada, quando alguém tenta incluí-la numa lista, então o sistema recusa.
- Dada uma questão arquivada, então ela não aparece na montagem automática nem na busca padrão (só com filtro de estado).

**UC12 — Clonar questão.**
- Dada qualquer questão, quando o usuário a clona, então surge uma nova questão idêntica (enunciado, tipo de resposta, gabaritos, anexos, temas, dificuldade), no estado **rascunho**, com o usuário como autor e referência à questão de origem.
- Dada uma questão, então o clone pertence **só aos grupos da original dos quais o usuário participa**; depois, na edição do rascunho, ele pode acrescentar ou retirar grupos (UC08) (D39).
- Dada uma questão dos grupos A e B e um usuário que só participa de A, quando ele a clona, então o clone pertence só a A.

**UC13 — Excluir questão em rascunho (qualquer membro do grupo).**
- Dada uma questão em rascunho, quando um membro de um dos seus grupos a exclui, então ela passa ao estado **excluída** (vai para a lixeira) (D30, D31).
- Dada uma questão fora do rascunho, quando alguém tenta excluí-la, então o sistema recusa.
- Dada uma questão excluída, então ela não aparece em buscas nem na montagem de listas, não pode ter **nada** editado — nem os grupos — e não pode ser clonada. Só aparece na visão "Lixeira".

**UC14 — Restaurar questão da lixeira (qualquer membro do grupo).**
- Dada uma questão excluída, quando um membro de um dos seus grupos a restaura, então ela volta a **rascunho**, com todos os dados intactos (D31).
- Dado um usuário que não participa de nenhum grupo da questão, quando tenta restaurá-la, então o sistema recusa.

**UC15 — Esvaziar lixeira (Administrador).**
- Dada a lixeira, quando o administrador a esvazia (por inteiro ou escolhendo questões), então as questões são removidas definitivamente, com seus gabaritos e anexos exclusivos (D32).
- Dado um professor ou monitor, quando tenta esvaziar a lixeira, então o sistema recusa.
- O sistema **nunca** esvazia a lixeira automaticamente (D33).
- Dada uma questão removida definitivamente que era origem de um clone, então o clone continua existindo, sem a referência de origem.

**UC16 — Buscar questões (todos).** Filtros: tema, faixa ou intervalo de dificuldade, tipo de resposta, estado, texto livre, autor, grupo.
- Dado um usuário, então a busca só retorna questões que pertencem a pelo menos um grupo do qual ele participa.
- Dado o comportamento padrão, então questões arquivadas não aparecem, a menos que o filtro de estado as inclua.
- Questões excluídas nunca aparecem na busca; só na visão "Lixeira".
- Dado um texto livre com palavras, então a busca encontra os enunciados que as contêm sem diferenciar acentos nem maiúsculas e considerando variações das palavras (ex.: "vetor" encontra "vetores") (D38).
- Dado um texto livre que é um trecho de código ou nome de variável (ex.: `vet[i]`), então a busca encontra os enunciados que contêm esse trecho exato (D38).

**UC17 — Compartilhar questão entre grupos (Professor).**
- Dado um professor que participa dos grupos A e B, e uma questão de A, quando ele a compartilha com B, então a questão passa a pertencer a A e B (D26).
- Dado um professor que não participa do grupo de destino, quando ele tenta compartilhar, então o sistema recusa.
- Dada uma questão que está numa lista do grupo G, quando alguém tenta retirá-la de G, então o sistema recusa (RN11, D26).
- Dada uma questão excluída, quando alguém tenta alterar seus grupos, então o sistema recusa (D31).
- Dada uma questão, então ela pertence sempre a pelo menos um grupo.

### Listas

**UC18 — Montar lista manualmente (Professor, Monitor).** Criar, escolher grupos da lista, adicionar e remover questões, definir a ordem; apagar listas vazias. Listas não têm pontuação (D40).
- Dada uma questão em rascunho ou arquivada, quando alguém tenta adicioná-la a uma lista, então o sistema recusa.
- Dada uma questão submetida, quando ela é adicionada a uma lista, então passa a **utilizada**.
- Dada uma questão utilizada removida de uma lista, então ela continua **utilizada**.
- Dada uma lista dos grupos G1 e G2, quando alguém tenta adicionar uma questão que não pertence a G1 **e** G2, então o sistema recusa (RN11).
- Dada uma questão já presente na lista, quando alguém tenta adicioná-la de novo, então o sistema impede.
- Dada uma lista sem questões, quando um membro de um dos seus grupos a apaga, então ela é removida (D36).
- Dada uma lista com pelo menos uma questão, quando alguém tenta apagá-la, então o sistema recusa (RN13).

**UC19 — Montar lista automaticamente (Professor, Monitor).** Critérios (ex.: "6 de vetores: 2 fáceis, 4 médias; só nunca utilizadas"). O sistema **sugere** questões; nada é gravado até o usuário confirmar (D37).
- Só considera questões submetidas ou utilizadas que pertençam a todos os grupos da lista.
- Dada uma montagem automática, então nenhuma lista é alterada e nenhuma questão muda de estado; o usuário confirma incluindo na lista as questões sugeridas (UC18).
- Dado que **não** existem questões suficientes, então o sistema informa o déficit por critério, junto com a sugestão parcial, e **não completa silenciosamente**.

**UC20 — Exportar lista (Professor, Monitor).** Formato (LaTeX ou DOCX), template, com ou sem gabarito.
- Dada uma exportação "sem gabarito", então nenhum gabarito aparece no arquivo.
- Dado um enunciado com bloco de código, então o código sai formatado como código.
- Dado um enunciado ou gabarito com imagem, então a imagem é incluída (no LaTeX, em um .zip com as imagens).
- Dado um export LaTeX, então o projeto gerado **compila sem erros no Overleaf** (verificável no CI).

### Uso das questões

**UC21 — Consultar uso de uma questão (todos).** Em quais listas a questão aparece (D35).
- Dada uma questão visível ao usuário, quando ele consulta o uso, então o sistema mostra as listas que a contêm e que ele enxerga (título, autor, data e grupos) e o **número total** de listas que a contêm.
- Dada uma lista que contém a questão mas pertence só a grupos dos quais o usuário não participa, então ela entra no total, sem nenhum outro dado.
- Dada uma questão que nunca entrou numa lista, então o uso mostra zero listas.
- Dada uma questão utilizada que foi removida de todas as listas, então o uso mostra zero listas, e a questão continua utilizada (D19).

## 7. Regras de negócio

- **RN01** Toda questão fora do rascunho tem **enunciado não vazio**, exatamente **um** tipo de resposta, **pelo menos um** tema, **dificuldade** definida e **pelo menos um** gabarito (D34).
- **RN02** Temas, tipos de resposta, faixas, templates, usuários e grupos são mantidos só pelo administrador.
- **RN03** Só questões em rascunho podem ser excluídas (ir para a lixeira). Remoção definitiva só acontece quando o administrador esvazia a lixeira, sempre manualmente. Fora isso, nada é apagado: é desativado ou arquivado. Única exceção: listas vazias (RN13).
- **RN04** Dificuldade é float; o rótulo vem da faixa que a contém. Faixas não se sobrepõem.
- **RN05** Uma questão pode ter vários gabaritos, de tipos diferentes. Gabaritos são sempre modelos.
- **RN06** Montagem automática nunca completa uma lista com questões fora dos critérios, e nunca grava nada sem confirmação do usuário (D37).
- **RN07** Só questões **submetidas** ou **utilizadas** entram em listas.
- **RN08** Enunciado, tipo de resposta e gabaritos só são editáveis no estado rascunho. A dificuldade é editável em todos os estados, exceto excluída.
- **RN09** Só professor submete, devolve, arquiva e desarquiva. Utilizada nunca volta a rascunho ou submetida. Só utilizada pode ser arquivada. Excluir e restaurar: qualquer membro do grupo. Na questão excluída nada é editável.
- **RN10** Questões e listas pertencem a **um ou mais** grupos. Um usuário acessa uma questão ou lista se participa de pelo menos um dos seus grupos. Ninguém põe ou tira uma questão de um grupo do qual não participa.
- **RN11 (invariante)** Uma lista só pode pertencer ao grupo G se **todas** as suas questões pertencerem a G.
- **RN12** Toda transição de estado (inclusive exclusão e restauração) e todo esvaziamento da lixeira são registrados (quem, quando, o quê).
- **RN13** Só listas **sem questões** podem ser apagadas. Uma lista com questões é o registro do uso delas (D36).

## 8. Modelo de domínio (conceitual)

Nível conceitual. Detalhes físicos serão decididos no design e registrados em ADRs.

```mermaid
erDiagram
    USUARIO }o--o{ GRUPO : "participa de"
    QUESTAO }o--|{ GRUPO : "pertence a"
    LISTA }o--|{ GRUPO : "pertence a"
    USUARIO ||--o{ QUESTAO : "é autor de"
    QUESTAO }o--|{ TEMA : "trata de"
    TIPO_RESPOSTA ||--o{ QUESTAO : "classifica"
    QUESTAO ||--o{ GABARITO : "tem"
    QUESTAO }o--o{ ANEXO : "usa no enunciado"
    GABARITO }o--o| ANEXO : "pode ser"
    QUESTAO |o--o{ QUESTAO : "foi clonada de"
    QUESTAO ||--o{ REGISTRO_AUDITORIA : "registra"
    LISTA ||--|{ ITEM_LISTA : "contém"
    QUESTAO ||--o{ ITEM_LISTA : "aparece em"
    USUARIO ||--o{ LISTA : "monta"
    FAIXA_DIFICULDADE }o..o{ QUESTAO : "rotula (por intervalo)"
    TEMPLATE ||..o{ LISTA : "usado na exportação"
```

| Entidade | Atributos principais |
|---|---|
| **Usuario** | nome, e-mail, papel (global), ativo |
| **Grupo** | nome, descrição, membros |
| **Questao** | grupos, autor, estado, enunciado (Markdown), tipo de resposta, dificuldade (float), temas, questão de origem (clone), datas |
| **RegistroAuditoria** | questão (ou seu identificador, se excluída), ação (transição de estado / esvaziamento da lixeira), estado anterior e novo, usuário, data |
| **TipoResposta** | nome, descrição, ativo |
| **Tema** | nome, descrição, ativo |
| **FaixaDificuldade** | rótulo, valor mínimo, valor máximo |
| **Gabarito** | questão, tipo (texto, imagem, caso de teste), texto / anexo / entrada + saída esperada, ordem |
| **Anexo** | nome, tipo MIME, local de armazenamento |
| **Template** | nome, formato (LaTeX/DOCX), arquivo, enviado por, data |
| **Lista** | grupos, título, descrição, autor, data |
| **ItemLista** | lista, questão, ordem |

## 9. Requisitos não funcionais

- **RNF01** Backend em Python (FastAPI), banco PostgreSQL, API REST documentada via OpenAPI.
- **RNF02** Autenticação obrigatória; autorização por papel e por grupo (seção 5).
- **RNF03** Migrations versionadas no repositório; nenhum ajuste manual no banco. Forma e ferramenta: ver ADR-002 e ADR-003.
- **RNF04** Testes automatizados para todos os critérios de aceite, para **todas as transições do ciclo de vida** (permitidas e proibidas) e para a **invariante RN11**; CI obrigatório antes de merge.
- **RNF05** Dados pessoais mínimos (nome e e-mail de professores e monitores).
- **RNF06** Modelo de dificuldade preparado para cálculo futuro (ex.: ELO) sem mudança de esquema da questão.

## 10. Decisões tomadas

| # | Data | Decisão |
|---|---|---|
| **D1** | 2026-12-04 | Monitor pode pesquisar, ver gabaritos e questões de prova, montar listas. Não edita classificação de questões fora do rascunho |
| **D2** | 2026-12-04 | Questões são compartilhadas — refinada por D12 e D21 |
| **D3** | 2026-12-04 | Uma questão pode ter vários gabaritos |
| **D4** | 2026-12-04 | Temas são uma lista plana |
| **D5** | 2026-12-04 | Dificuldade é float com faixas nomeadas; futuramente calculada por algo como ELO |
| **D6** | 2026-12-04 | ~~Editar questão gera nova versão~~ — **substituída por D17** |
| **D7** | 2026-12-04 | Não há questões objetivas; gabaritos são sempre modelos |
| **D8** | 2026-12-04 | Enunciados podem ter imagens |
| **D9** | 2026-12-04 | Templates LaTeX e DOCX; o usuário escolhe na exportação |
| **D10** | 2026-12-05 | Ciclo de vida: rascunho → submetida → utilizada. Submetida bloqueia enunciado e gabaritos, mas permite editar tema e dificuldade |
| **D11** | 2026-12-05 | Monitor cria questões e edita as suas em rascunho. Só o professor submete e devolve ao rascunho |
| **D12** | 2026-12-05 | Questões pertencem a grupos de usuários; instalação simples usa o grupo "geral" — refinada por D21 |
| **D13** | 2026-12-05 | ~~Faixas iniciais fixas~~ — **substituída por D24** |
| **D14** | 2026-12-05 | Operação "clonar questão": cópia idêntica no estado rascunho — grupos refinados por D39 |
| **D15** | 2026-12-05 | Templates são enviados pelo administrador via upload |
| **D16** | 2026-12-05 | Utilizada nunca volta a rascunho ou submetida |
| **D17** | 2026-12-05 | Não há versionamento de questões; alterar questão utilizada = clonar |
| **D18** | 2026-12-05 | Monitor monta listas com questões submetidas ou utilizadas; a transição indireta submetida → utilizada causada por ele é aceita |
| **D19** | 2026-12-05 | Entrar numa lista torna a questão utilizada, em definitivo (o sistema não controla aplicação de listas) |
| **D20** | 2026-12-05 | Papel do usuário é global |
| **D21** | 2026-12-05 | Questões e listas podem pertencer a vários grupos; lista só pertence a G se todas as suas questões pertencem a G |
| **D22** | 2026-12-05 | Rascunhos são visíveis para todo o grupo |
| **D23** | 2026-12-05 | Estado **arquivada**: questão continua visível nas listas antigas, mas não entra em novas (ex.: questão de IMC com conteúdo gordofóbico) |
| **D24** | 2026-12-05 | Faixas de dificuldade são definidas inteiramente pelo administrador |
| **D25** | 2026-12-05 | "Tema" = tópico da ementa; "conteúdo da questão" = enunciado |
| **D26** | 2026-12-05 | Compartilhar/retirar questão de grupo: professor que participa de ambos os grupos. Retirar de G é bloqueado se a questão está numa lista de G |
| **D27** | 2026-12-05 | Só questões **utilizadas** podem ser arquivadas; uma submetida inadequada volta ao rascunho e é corrigida |
| **D28** | 2026-12-05 | Arquivada pode ser desarquivada, voltando a utilizada |
| **D29** | 2026-12-05 | Dificuldade é editável também em questões arquivadas (necessário para o ELO futuro) |
| **D30** | 2026-12-05 | Rascunhos podem ser excluídos por qualquer membro do grupo; pressupõe-se confiança entre membros — refinada por D31 (exclusão vai para a lixeira) |
| **D31** | 2026-12-05 | **Lixeira**: excluir move o rascunho para o estado "excluída". Qualquer membro do grupo pode restaurar. Na questão excluída nada pode ser editado, nem os grupos |
| **D32** | 2026-12-05 | Remoção definitiva (esvaziar lixeira) é exclusiva do **Administrador**; não há papel novo |
| **D33** | 2026-12-05 | A lixeira é esvaziada **só manualmente**; não há remoção automática |
| **D34** | 2026-12-06 | Para submeter, a questão precisa de enunciado não vazio, tipo de resposta, tema, **dificuldade** e **pelo menos um gabarito** (RN01 ampliada) |
| **D35** | 2026-12-06 | Novo **UC21 — Consultar uso de uma questão**: mostra as listas visíveis ao usuário e o total de listas, sem revelar as de outros grupos |
| **D36** | 2026-12-06 | Só **listas vazias** podem ser apagadas; uma lista com questões é o registro do uso delas (RN13) |
| **D37** | 2026-12-06 | A montagem automática **só sugere**; nada é gravado até o usuário confirmar, porque incluir uma questão numa lista a torna utilizada para sempre |
| **D38** | 2026-12-06 | Texto livre da busca combina **busca textual em português** (sem acentos, com variações das palavras) e **busca por trecho exato** (código e nomes de variáveis) |
| **D39** | 2026-12-06 | O clone fica **só nos grupos da original dos quais o usuário participa**; no rascunho, os grupos são editáveis (acrescentar e retirar), sempre entre grupos de que o editor participa |
| **D40** | 2026-12-07 | Listas **não têm pontuação**: atribuir nota às questões não fica a cargo do sistema. O fluxo de exportação do ADR-007 citava "cada questão numerada com sua pontuação"; esse detalhe deixa de existir, sem alterar a decisão daquele ADR |
| **D41** | 2026-12-07 | Registrado como evolução futura: montagens automáticas que **equilibram a dificuldade**, especialmente com o ELO. A v1 escolhe ao acaso dentro dos critérios, mas deixa a forma de escolha substituível |

## 11. Suposições confirmadas

Propostas por Claude e **confirmadas pelo Prof. André** (S1–S10 em 2026-12-05; S11–S12 em 2026-12-07). Têm o mesmo peso das decisões da seção 10.

| # | Suposição |
|---|---|
| **S1** | Monitor pode clonar questões |
| **S2** | Faixa de dificuldade inclui o mínimo e exclui o máximo |
| **S3** | Instalação nova já tem o grupo "geral" |
| **S4** | Rascunho pode ser salvo incompleto, mas não submetido |
| **S5** | Questão arquivada continua nas listas antigas, inclusive em novas exportações delas |
| **S6** | Tema de questão arquivada não é editável |
| **S7** | Transições de estado (inclusive exclusão e restauração) e esvaziamentos da lixeira são registrados em auditoria |
| **S8** | Remover definitivamente a questão de origem de um clone não afeta o clone (só remove a referência) |
| **S9** | Questão excluída não pode ser clonada (precisa ser restaurada antes) |
| **S10** | O administrador pode esvaziar a lixeira inteira ou escolher questões específicas |
| **S11** | Uma lista vazia pode ser apagada por qualquer membro de um dos seus grupos, como na exclusão de rascunhos (D30, D36) |
| **S12** | No rascunho, quem pode editar a questão só acrescenta ou retira grupos dos quais participa, e a questão nunca fica sem grupo (D39) |

**Nenhuma questão em aberto.**
