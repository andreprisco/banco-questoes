# ADR-006 — Autenticação

- **Status:** Aceito
- **Data:** 2026-12-05
- **Decisor:** Prof. André Prisco Vargas
- **Relacionado a:** ADR-004 (banco como garantia final); requisitos v1.3 — RNF02 (autenticação obrigatória), RNF05 (dados pessoais mínimos), UC04 (gerenciar usuários)

## Contexto

Todo acesso ao sistema exige autenticação (RNF02). O decisor optou por **login próprio** na v1. A integração com o **gov.br** fica registrada para uma versão futura.

Fatores que pesam:

1. **Não há cadastro aberto:** usuários são criados pelo administrador (UC04).
2. **Desativar um usuário precisa ter efeito imediato** (UC04): um monitor que sai da bolsa não pode continuar acessando com uma sessão antiga.
3. **O local de execução ainda não foi definido**, então não se pode contar com envio de e-mail na v1.
4. **O cliente futuro** (front-end, candidato Flutter) pode ser web ou aplicativo: a API não deve depender de cookies de navegador.
5. Dados pessoais mínimos (RNF05).

## Decisões

### 1. Armazenamento de senhas: Argon2id
Senhas nunca são guardadas; guarda-se o hash **Argon2id**, algoritmo atualmente recomendado para senhas. Ele é **lento e consome muita memória de propósito**: o login fica uma fração de segundo mais lento (imperceptível), mas um atacante que roube o banco passa de bilhões para poucas milhares de tentativas por segundo. Alternativas descartadas: bcrypt (aceitável, mas mais antigo e com limite de 72 bytes de senha); SHA-256 com sal (rápido demais, inadequado para senhas).

### 2. Sessões: tokens opacos guardados no banco ✅ (em vez de JWT)

| Opção | Prós | Contras |
|---|---|---|
| **JWT** (token assinado, sem estado no servidor) | Popular; não consulta o banco a cada requisição | **Não dá para revogar** antes de expirar: desativar um usuário não derruba suas sessões, o que viola o fator 2. Contornar isso exige uma lista de revogação no banco, e aí o JWT perde sua vantagem |
| **Token opaco no banco** ✅ | Revogação imediata (logout, desativação, troca de senha); simples de entender e testar | Uma consulta ao banco por requisição (irrelevante para a carga prevista) |

Detalhes:
- O token é um valor aleatório longo, entregue ao cliente no login e enviado em cada requisição no cabeçalho `Authorization: Bearer ...`.
- No banco guarda-se **só o hash do token** (se o banco vazar, os tokens não servem).
- **Validade configurável** (proposta: 12 horas, renovada a cada uso).
- Desativar o usuário ou trocar a senha **revoga todas as sessões dele**, garantido no banco.

### 3. Ciclo de vida da conta (sem e-mail na v1)
- O administrador cria o usuário com uma **senha provisória**.
- No primeiro login, o usuário é **obrigado a trocar a senha** antes de usar o sistema.
- "Esqueci minha senha": o administrador define uma nova senha provisória. A recuperação por e-mail depende de onde o sistema vai rodar e fica para uma versão futura.
- O **primeiro administrador** é criado por um comando de linha (`make criar-admin`), já que ainda não existe ninguém para criá-lo pela API.

### 4. Política de senhas
- Mínimo de **12 caracteres**, sem regras obrigatórias de composição (maiúsculas, símbolos etc.), que tendem a gerar senhas previsíveis.
- A tela de troca de senha **incentiva o uso de frases** (ex.: `cafe com leite no inverno`): longas, mas fáceis de lembrar. Espaços são permitidos.
- Recusar senhas que estão numa lista de senhas comuns.
- Referência: o NIST SP 800-63B-4 exige no mínimo 15 caracteres quando a senha é o único fator de autenticação (8 com dois fatores) e considera o comprimento o principal fator de força. O mínimo de 12 é um meio-termo consciente entre esse padrão e a facilidade de uso; a autenticação em dois fatores numa versão futura reduz esse risco.
- **Modelo de ameaça:** o sistema guarda questões de provas futuras; alunos têm motivação concreta para tentar acessar contas, em especial as de monitores.

### 5. Proteção contra tentativa e erro
Após **5 tentativas de login erradas** seguidas para a mesma conta, o login dessa conta fica bloqueado por **15 minutos**. Tentativas são registradas no banco.

### 6. Preparação para o gov.br
- A autenticação fica atrás de uma interface (`ProvedorAutenticacao`). A v1 implementa só o provedor "senha local"; o gov.br será outro provedor.
- O gov.br usa **OpenID Connect / OAuth 2**, padrão de mercado, e a integração é **restrita a órgãos e entidades públicas**: a FURG precisaria fazer a adesão institucional.
- **Atenção para o ADR futuro:** o gov.br identifica pessoas pelo **CPF**. Vincular contas exigirá guardar o CPF, o que precisa ser reavaliado frente ao RNF05 (dados pessoais mínimos) e à LGPD.

### Fora da v1
- Autenticação em dois fatores (2FA).
- Login social (Google etc.).
- Recuperação de senha por e-mail.
- HTTPS é obrigatório em produção, mas depende do local de execução; será tratado na decisão de implantação.

## Recomendação de Claude

Aceitar as decisões 1 a 6 acima.

## Decisão

Aceita pelo Prof. André em 2026-12-05: decisões 1 a 6 conforme descritas, incluindo os valores propostos (sessão de 12 horas renovada a cada uso; senha com mínimo de 12 caracteres, com incentivo a frases; bloqueio de 15 minutos após 5 tentativas erradas).

Discussão registrada: o decisor considerou inicialmente 12 caracteres excessivo; após comparar com a referência do NIST (15 caracteres para fator único) e considerar o modelo de ameaça (alunos interessados em provas), manteve 12 com incentivo a frases-senha.

## Consequências

**Positivas**
- Desativação de usuários e logout com efeito imediato, garantidos no banco.
- Nenhuma dependência de infraestrutura externa (e-mail, provedores de identidade) na v1.
- Caminho preparado para o gov.br sem reescrever o resto do sistema.

**Negativas / custos**
- Recuperação de senha depende do administrador, o que dá algum trabalho manual a ele.
- Uma consulta ao banco por requisição para validar o token.
- A segurança das senhas e sessões é responsabilidade nossa (com login próprio, não há um provedor externo cuidando disso). Por isso, os testes devem cobrir: hash correto, revogação, bloqueio por tentativas e troca obrigatória de senha.
