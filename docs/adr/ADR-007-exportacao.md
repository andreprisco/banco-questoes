# ADR-007 — Exportação de listas (LaTeX e DOCX)

- **Status:** Aceito
- **Data:** 2026-12-05
- **Decisor:** Prof. André Prisco Vargas
- **Relacionado a:** ADR-005 (anexos e templates); requisitos v1.3 — D9, D15, UC06 (templates), UC20 (exportar lista)

## Contexto

Exportar uma lista (UC20) significa transformar questões cujo enunciado e gabaritos estão em **Markdown** (com blocos de código e imagens) em:

- um projeto **LaTeX** (`.tex` + imagens, em `.zip`) que **compila sem erros no Overleaf**;
- um arquivo **DOCX**.

A exportação usa o **template** escolhido pelo usuário (enviado pelo administrador) e pode incluir ou não os gabaritos.

Fatores que pesam:
1. Dois formatos de saída muito diferentes a partir da mesma origem.
2. Fidelidade: código formatado como código, imagens no lugar certo, acentuação correta.
3. **Segurança:** o enunciado é escrito por usuários. Se ele puder carregar comandos LaTeX crus, um usuário pode quebrar o documento, ou algo pior, como comandos que leem arquivos durante a compilação.
4. Volume de código a escrever e revisar.

## Opções consideradas

### Opção A — Pandoc como motor de conversão ✅
O Pandoc é um conversor de documentos consolidado, que lê Markdown e escreve, entre outros, LaTeX e DOCX.
- **LaTeX:** o template é um arquivo `.tex` com variáveis do Pandoc (`$title$`, `$body$` etc.).
- **DOCX:** o template é um **documento de referência** (`reference.docx`). O conteúdo dele é ignorado, mas estilos, margens, tamanho de página, cabeçalho e rodapé são aplicados ao documento gerado.
- ✔ Um só motor para os dois formatos; destaque de sintaxe de código; imagens; fórmulas matemáticas (viram equações nativas do Word no DOCX).
- ✔ Muito pouco código nosso para escrever e revisar.
- ✘ Binário externo (como o dbmate do ADR-003).
- ✘ No DOCX, o template controla a **aparência**, não a estrutura: o cabeçalho e o rodapé são fixos (não dá para pôr, por exemplo, o título da lista no cabeçalho; ele vai no corpo).

### Opção B — Conversão própria (parser de Markdown + Jinja2 para LaTeX + docxtpl para DOCX)
- ✔ Controle total sobre cada detalhe, inclusive campos dinâmicos no cabeçalho do DOCX.
- ✘ Dois renderizadores escritos por nós (Markdown→LaTeX e Markdown→DOCX), com todos os casos de borda (escape de caracteres especiais, listas aninhadas, tabelas, código). Muito código para pouca vantagem.

### Opção C — Gerar só LaTeX e converter para DOCX
- ✘ A conversão de LaTeX para DOCX perde qualidade; o DOCX viraria um formato de segunda classe.

## Como a exportação funciona (opção A)

1. **A aplicação monta um único documento Markdown da lista:** metadados (título, data, etc.) e, em ordem, cada questão numerada com sua pontuação. Os gabaritos entram **só se** a opção "com gabarito" estiver marcada. Essa decisão é da regra de negócio, em Python, e não do template.
2. **As imagens** (anexos, ADR-005) são gravadas numa pasta temporária, e o Markdown aponta para elas.
3. **O Pandoc converte:**
   - LaTeX → `.tex` com o template escolhido; o `.tex` e as imagens vão para um `.zip`.
   - DOCX → `.docx` com o documento de referência escolhido; as imagens já vão embutidas.
4. O arquivo é devolvido ao usuário.

## Diretrizes

1. **Sem LaTeX ou HTML crus nos enunciados.** O Pandoc roda com as extensões `raw_tex` e `raw_html` **desligadas**: tudo o que o usuário escreve é tratado como texto e escapado corretamente. Fórmulas matemáticas entre `$...$` continuam funcionando.
2. **Template padrão incluído:** o sistema vem com um template LaTeX e um DOCX de referência prontos, e com a **lista documentada das variáveis** disponíveis para quem for criar templates.
3. **Validação no upload (UC06):** template LaTeX precisa conter `$body$`; template DOCX precisa ser um `.docx` válido. Ao enviar, o sistema gera uma lista de exemplo com o template e recusa o template se a geração falhar.
4. **Testes:** o CI exporta listas de exemplo (com código, imagens, acentos, fórmulas, com e sem gabarito) e **compila o `.tex` com o mesmo compilador usado no Overleaf**, garantindo o critério de aceite "compila sem erros" (UC20).
5. A exportação fica atrás de uma interface (`Exportador`), como o armazenamento (ADR-005) e a autenticação (ADR-006).

## Recomendação de Claude

**Opção A (Pandoc)**, com o fluxo e as diretrizes acima.

## Decisão

Aceita pelo Prof. André em 2026-12-05 (que já tem experiência prévia com o Pandoc):

1. **Opção A — Pandoc** como motor de conversão, com o fluxo e as diretrizes 1 a 5 descritos acima.
2. **Fórmulas matemáticas:** podem aparecer em enunciados e gabaritos; entram no conjunto de testes de exportação (LaTeX e DOCX).
3. **Template DOCX controla apenas a aparência** (estilos, margens, cabeçalho e rodapé fixos); o título da lista vai no corpo do documento. Limitação aceita.
4. **Compilador LaTeX: pdfLaTeX** (padrão do Overleaf). O template LaTeX padrão é escrito para pdfLaTeX, e o CI compila com pdfLaTeX.

## Consequências

**Positivas**
- Pouco código próprio: a conversão é feita por uma ferramenta madura.
- Os dois formatos saem da mesma origem, com o mesmo conteúdo.
- Enunciados não conseguem injetar comandos no documento.

**Negativas / custos**
- Mais um binário externo no ambiente (Pandoc) e uma instalação de LaTeX no CI (pesada, mas só no CI).
- Templates LaTeX usam a linguagem de template do Pandoc, que o administrador precisa conhecer (mitigado pelo template padrão e pela documentação das variáveis).
- Cabeçalho e rodapé do DOCX são fixos.
