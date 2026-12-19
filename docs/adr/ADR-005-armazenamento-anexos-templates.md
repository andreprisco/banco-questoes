# ADR-005 — Armazenamento de anexos e templates

- **Status:** Aceito
- **Data:** 2026-12-05
- **Decisor:** Prof. André Prisco Vargas
- **Relacionado a:** ADR-002, ADR-004; requisitos v1.3 — D8 (imagens em enunciados), D3/RN05 (gabaritos de imagem), D9/D15 (templates por upload), UC06, UC12, UC15

## Contexto

O sistema guarda dois tipos de arquivo:

- **Anexos:** imagens usadas em enunciados e gabaritos (fluxogramas, prints, diagramas).
- **Templates:** arquivos LaTeX e DOCX enviados pelo administrador para a exportação de listas.

Fatores que pesam:

1. **O local de execução em produção ainda não foi definido** (servidor da FURG, nuvem ou outro). A solução precisa funcionar bem localmente agora e ser trocável depois.
2. **Volume pequeno:** um banco de questões de uma disciplina deve ter de centenas a poucos milhares de imagens, quase todas com menos de 1 MB.
3. **Consistência:** clonar uma questão copia seus anexos (UC12); esvaziar a lixeira remove os anexos que só aquela questão usava (UC15). Arquivos e registros não podem ficar dessincronizados.
4. **Controle de acesso:** uma imagem só pode ser vista por quem enxerga a questão (membros dos grupos dela).
5. O ADR-004 adotou o princípio de que o banco é a garantia final de consistência.

## Opções consideradas

### Opção A — Bytes no PostgreSQL (`bytea`) ✅
- ✔ **Consistência transacional:** o arquivo e o registro entram e saem na mesma transação; não existe arquivo órfão nem registro apontando para arquivo inexistente.
- ✔ **Um único backup** (`pg_dump`) contém tudo. Isso pesa muito enquanto não se sabe onde o sistema vai rodar.
- ✔ Controle de acesso natural: as imagens só saem pela API, que verifica o grupo.
- ✔ Nenhum serviço extra no Docker Compose.
- ✘ O banco cresce com os arquivos; para volumes grandes (gigabytes), seria a opção errada. Não é o caso previsto.

### Opção B — Pasta no sistema de arquivos, metadados no banco
- ✔ Simples; banco menor.
- ✘ Dois lugares para fazer backup e manter sincronizados; sem transação entre disco e banco.
- ✘ Depende de onde o sistema roda (volume persistente no contêiner, permissões de pasta no servidor).

### Opção C — Armazenamento de objetos compatível com S3 (MinIO local; nuvem depois)
- ✔ Padrão em nuvem; escala para volumes grandes.
- ✘ Mais um serviço para subir, configurar e testar; mesmos problemas de sincronização da opção B.
- ✘ Desproporcional para o volume previsto, e prematuro sem saber onde o sistema vai rodar.

## Diretrizes de implementação

1. **Interface de armazenamento.** O código acessa arquivos só por uma interface (`ArmazenamentoArquivos`: guardar, ler, remover). A implementação da v1 grava no PostgreSQL. Se um dia o sistema for para a nuvem e o volume crescer, troca-se a implementação (com novo ADR), sem mexer no resto do código.
2. **Anexos endereçados por conteúdo.** Cada anexo é identificado pelo **hash SHA-256** dos seus bytes. A mesma imagem enviada duas vezes é guardada uma só vez, e **clonar uma questão reaproveita os anexos em vez de duplicá-los**.
3. **Remoção por referência.** Ao esvaziar a lixeira, um anexo só é apagado se nenhuma outra questão ou gabarito o referencia. Fica garantido no banco, coerente com o ADR-004.
4. **Validação do tipo pelo conteúdo** (os primeiros bytes do arquivo), nunca pela extensão ou pelo que o navegador declara.
5. **Limite de tamanho** por arquivo, configurável (proposta: 5 MB).
6. **Formatos de imagem aceitos na v1: PNG e JPEG.** São os que o LaTeX (via `\includegraphics`) e o DOCX aceitam diretamente. SVG fica fora: exige conversão na exportação e, se exibido no navegador, pode carregar scripts maliciosos.
7. **Templates** seguem a mesma interface e a mesma tabela de armazenamento, com metadados próprios (nome, formato, quem enviou, quando).
8. **Entrega das imagens pela API** (`GET /anexos/{id}`), sempre verificando se o usuário participa de algum grupo de alguma questão que usa o anexo.

## Recomendação de Claude

**Opção A**, com as diretrizes acima. A interface de armazenamento é o que deixa a decisão reversível enquanto o local de execução não for definido.

## Decisão

Aceita pelo Prof. André em 2026-12-05:

1. **Opção A** — anexos e templates armazenados no PostgreSQL (`bytea`), acessados exclusivamente pela interface `ArmazenamentoArquivos`.
2. **Diretrizes de implementação** 1 a 8, conforme descritas.
3. **Formatos de imagem da v1: apenas PNG e JPEG** (confirmado pelo decisor).
4. **Limite de 5 MB por arquivo**, configurável (confirmado pelo decisor).

## Consequências

**Positivas**
- Nenhuma inconsistência possível entre arquivos e registros.
- Backup e restauração com uma única ferramenta.
- Clonagem barata (sem cópia de bytes) e remoção segura de anexos.
- Decisão reversível pela interface de armazenamento.

**Negativas / custos**
- O tamanho do banco inclui os arquivos; backups ficam proporcionalmente maiores.
- Ler imagens passa pela API e pelo banco, um pouco mais lento que servir arquivos estáticos (irrelevante para o volume previsto).
