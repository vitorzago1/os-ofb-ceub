# Ficha 6 · Registro de decisão de arquitetura (ADR)

**Ficha 6 de 10** · Tema: registro de decisão (ADR) · Responsável: Matheus · Situação em 04/12/2026

*O que é difícil de reverter precisa de justificativa escrita.*

Há três decisões de arquitetura registradas, na [pasta dos ADRs](../07-sustentacao-e-encerramento/02-adrs/). Esta ficha traz o **ADR-001**, porque é a decisão mais estrutural das três: o próprio ADR diz que ela é a mais difícil de reverter, já que trocar o banco ou o framework depois mexe em modelos, rotas e testes. As outras duas partem dela: o ADR-002 detalha a camada de regras de negócio desse monólito, e o ADR-003 contorna um limite do SQLite (valores guardados como ponto flutuante). Esta ficha também serve de resposta à pergunta 2 do banco de perguntas do Caderno: "Qual decisão de arquitetura é a mais difícil de reverter e por quê?".

**Título da decisão (ADR-001):** manter Flask + SQLite num monólito em camadas ([ADR-001 completo](../07-sustentacao-e-encerramento/02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md)).

**Status:** ☐ proposta · ☒ aceita · ☐ substituída. Aceita em 01/12/2026.

**Contexto e problema:** a Release 2.0 parte do código-base entregue pelo professor (tag `v1.0.0`): Flask, Flask-SQLAlchemy e SQLite, tudo num processo só. O grupo tem seis dias, está no 2º semestre e precisa evoluir o sistema, não reescrevê-lo. O volume de dados é o de uma demonstração: dezenas de contratos e ordens e poucos usuários ao mesmo tempo. A pergunta é: vale trocar de framework, de banco ou de arquitetura antes de acrescentar as funcionalidades F1, F2 e F3?

**Decisão tomada:** manter as tecnologias (Flask e SQLite) e o monólito, organizado em três camadas.

| Camada | Arquivos | Responsabilidade |
| --- | --- | --- |
| Apresentação | `app.py` (rotas), `templates/`, `forms.py` | receber o pedido, validar o formulário, mostrar a tela |
| Regras de negócio | `workflow.py`, `services.py` | esteira de fiscalização, saldo, vigência, atraso (ver ADR-002) |
| Dados | `models.py` | tabelas e relacionamentos (SQLAlchemy) |

**Alternativas analisadas:**

1. Trocar para Django ou FastAPI. Descartada: reescreveria rotas, formulários e testes no meio do ciclo, sem ganho para o problema.
2. Trocar o SQLite pelo PostgreSQL. Descartada: exigiria um servidor de banco em cada máquina e no pipeline, e o volume atual não justifica.
3. Separar em API e front-end. Descartada: dobra o número de partes para implantar e testar.

**Justificativa com autor, obra e capítulo:** Ian Sommerville, *Engenharia de software*, 10. ed., Pearson Education do Brasil, 2018, cap. 6 (Projeto de arquitetura) e cap. 9 (Evolução de software). Sommerville trata a arquitetura como um conjunto de decisões de alto impacto sobre desempenho, segurança, disponibilidade e manutenibilidade. Num sistema pequeno e com prazo curto, o atributo que mais pesa é a manutenibilidade: a arquitetura em camadas separa responsabilidades e permite mudar uma camada sem reescrever as outras. No cap. 9, o mesmo autor lembra que evoluir um sistema que ainda atende costuma ser mais barato e menos arriscado do que trocá-lo por outro.

**Consequências positivas:**

- Nenhuma migração de dados nem de framework. Os 3 testes originais continuam valendo.
- Qualquer máquina com Python 3.12 sobe o sistema com `pip install` e um comando. O banco é um arquivo.
- O pipeline roda tudo em cerca de 1 minuto.

**Riscos e consequências negativas:**

- O SQLite não serve para muitos usuários gravando ao mesmo tempo. Para uso real, a troca de banco fica para a 3.0.
- O SQLite guarda valores em dinheiro como número de ponto flutuante. Por isso a soma é feita em `Decimal`, na aplicação (ADR-003).
- É a decisão mais difícil de reverter: trocar o banco ou o framework depois mexe em modelos, rotas e testes.

**Como a decisão será verificada na prática:**

- O pipeline instala o projeto do zero em Python 3.12 e roda os 95 testes a cada push na `main` e a cada pull request.
- O teste de retomada: o plano era um colega de outra equipe subir o sistema numa máquina limpa, só com o README. Em 04/12, o teste foi feito pela ferramenta de IA, num clone novo e com o cache do pip vazio, e não por outra equipe ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M08). O sistema subiu em 14 segundos, e o `/health` respondeu ok ([roteiro de retomada, seção 9](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#9-teste-de-retomada)). Se der tempo até a defesa, o teste é repetido com um colega de outra equipe.

## As outras decisões registradas

| ADR | Decisão | Status |
| --- | --- | --- |
| [ADR-002](../07-sustentacao-e-encerramento/02-adrs/ADR-002-regras-numa-camada-de-servico.md) | Regras de negócio numa camada de serviço (`workflow.py` e `services.py`), testável sem navegador | aceita em 02/12/2026 |
| [ADR-003](../07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md) | Saldo e atraso calculados na consulta, com soma em `Decimal` | aceita em 02/12/2026 |

Referências: SOMMERVILLE (2018), cap. 6 — Projeto de arquitetura; cap. 9 — Evolução de software. NYGARD (2011), *Documenting architecture decisions*, formato do registro.
