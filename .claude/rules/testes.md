---
paths:
  - "tests/**"
---
<!-- Regra por caminho: só entra no contexto quando o agente mexe nos testes. v1.0 (2026-12-07). Compilação LaTeX só no CI (Q4). -->
# Testes

- **Um teste por critério de aceite**, com a referência no nome: `test_uc09_submeter_sem_tema_recusa`, `test_rn11_adicionar_questao_de_outro_grupo_falha`. Para regras sem UC, use a RN, a D ou o ADR (`test_adr006_senha_nunca_gravada_em_claro`).
- **Regra que vive no banco tem também um teste por SQL direto** que tenta violá-la e espera o SQLSTATE próprio (`BQ...`) ou o erro da constraint. Isso prova que o banco barra mesmo quando a aplicação falha.
- **Matrizes com `pytest.mark.parametrize`:** os 25 pares de estados (I14), estado × campo (I16), estado × papel × autoria (I17). Os casos permitidos passam e todos os outros falham; não teste só uma amostra.
- **Isolamento:** cada teste roda numa transação desfeita no final (fixture do `conftest.py`). Não faça `commit` em teste. Exceção: testes de concorrência (I28), com conexões próprias e limpeza explícita.
- **Testes contra o PostgreSQL real** do Docker (porta 5433). Nunca SQLite, nunca mocks do banco.
- **Compilação LaTeX só no CI.** A máquina do professor não tem TeX Live. Testes que chamam o `pdflatex` levam o marcador `@pytest.mark.latex`: na máquina local são pulados quando o `pdflatex` não existe; no CI, a variável `EXIGIR_LATEX=1` faz o mesmo teste **falhar** em vez de pular. É a única exceção permitida à regra de não pular testes.
- **Determinismo:** relógio injetável em vez de `sleep`; semente fixa para a escolha ao acaso; nenhum acesso à rede.
- **Fixtures** de usuários, grupos e questões ficam no `conftest.py` ou em `tests/fabricas.py`; reutilize antes de criar outra.
- **Teste de autenticação de todas as rotas** (I05): toda rota nova precisa estar coberta por ele.
- Um teste que falhou e você não entende o porquê: pare e pergunte. Nunca o apague, pule ou afrouxe para passar.
