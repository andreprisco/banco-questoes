# ADR-001 — Linguagem, framework web e banco de dados

- **Status:** Aceito
- **Data:** 2026-12-05
- **Decisor:** Prof. André Prisco Vargas
- **Relacionado a:** RNF01 (documento de requisitos v1.2)

## Contexto

O Banco de Questões AED1 é, na v1, uma **API REST** que será consumida depois por um front-end ainda não definido (candidato: Flutter). O domínio é fortemente relacional: relações N:N (questão–grupo, questão–tema, lista–grupo), uma máquina de estados com cinco estados e uma invariante entre tabelas (RN11).

O professor domina Python e quer que o projeto fique dentro da sua zona de conforto técnica, para que o aprendizado se concentre no **processo** de desenvolvimento agêntico, não na tecnologia.

Fatores relevantes para desenvolvimento com agentes: tecnologias populares e bem documentadas são as que o agente conhece melhor; tipagem explícita e contratos gerados automaticamente reduzem erros do agente.

## Decisão

- **Linguagem:** Python 3.12 (versão disponível no ambiente Ubuntu do professor)
- **Framework web:** FastAPI
- **Banco de dados:** PostgreSQL

## Alternativas consideradas

| Alternativa | Por que não |
|---|---|
| **Django + Django REST Framework** | Traria um painel de administração pronto (cobriria boa parte dos UC01–UC06 quase de graça). Rejeitado porque o objetivo é uma API pura, com controle explícito das regras de domínio, e porque o professor preferiu FastAPI |
| **Flask** | Menos estrutura: sem validação nem OpenAPI nativos; mais código de infraestrutura para o agente escrever e para o professor revisar |
| **SQLite** | Simples, mas fraco em concorrência e diferente do PostgreSQL em tipos e restrições — testes passariam num banco e falhariam no outro |
| **MySQL / MariaDB** | Viável, mas sem vantagem sobre o PostgreSQL para este domínio; PostgreSQL já era requisito |

## Consequências

**Positivas**
- Especificação OpenAPI gerada automaticamente: vira o contrato com o futuro front-end.
- Validação de entrada com Pydantic, com tipos explícitos que o agente consegue seguir.
- PostgreSQL oferece restrições, transações e tipos robustos para proteger as regras de negócio no próprio banco.

**Negativas / custos**
- Sem painel de administração pronto: os casos de uso de administração precisam de endpoints próprios.
- FastAPI não impõe estrutura de projeto: a organização em camadas e a escolha de ORM precisam ser decididas por nós (ADR-002 e seguintes).
