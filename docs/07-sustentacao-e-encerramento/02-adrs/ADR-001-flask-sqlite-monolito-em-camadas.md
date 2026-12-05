# ADR-001: manter Flask + SQLite num monólito em camadas

- **Status:** aceita
- **Data:** 01/12/2026
- **Ficha:** 6 (registro de decisão de arquitetura)

## Contexto e problema

A Release 2.0 parte do código-base entregue pelo professor (tag `v1.0.0`): Flask, Flask-SQLAlchemy e SQLite, tudo num processo só. O grupo tem seis dias, está no 2º semestre e precisa evoluir o sistema, não reescrevê-lo. O volume de dados é o de uma demonstração: dezenas de contratos e ordens e poucos usuários ao mesmo tempo.

A pergunta é: vale trocar de framework, de banco ou de arquitetura antes de acrescentar as funcionalidades F1, F2 e F3?

## Decisão

Manter as tecnologias e o monólito, organizado em três camadas:

| Camada | Arquivos | Responsabilidade |
| --- | --- | --- |
| Apresentação | `app.py` (rotas), `templates/`, `forms.py` | receber o pedido, validar o formulário, mostrar a tela |
| Regras de negócio | `workflow.py`, `services.py` | esteira de fiscalização, saldo, vigência, atraso (ver ADR-002) |
| Dados | `models.py` | tabelas e relacionamentos (SQLAlchemy) |

## Alternativas analisadas

1. **Trocar para Django ou FastAPI.** Descartada: reescreveria rotas, formulários e testes no meio do ciclo, sem ganho para o problema.
2. **Trocar o SQLite pelo PostgreSQL.** Descartada: exigiria um servidor de banco em cada máquina e no pipeline. O volume atual não justifica.
3. **Separar em API e front-end.** Descartada: dobra o número de partes para implantar e testar.

## Justificativa

Sommerville (2018, cap. 6, Projeto de arquitetura) trata a arquitetura como um conjunto de decisões de alto impacto sobre desempenho, segurança, disponibilidade e manutenibilidade. Num sistema pequeno e com prazo curto, o atributo que mais pesa é a manutenibilidade: a arquitetura em camadas separa responsabilidades e permite mudar uma camada sem reescrever as outras. O mesmo autor (cap. 9, Evolução de software) lembra que evoluir um sistema que ainda atende costuma ser mais barato e menos arriscado do que trocá-lo por outro.

## Consequências positivas

- Nenhuma migração de dados nem de framework. Os 3 testes originais continuam valendo.
- Qualquer máquina com Python 3.12 sobe o sistema com `pip install` e um comando. O banco é um arquivo.
- O pipeline roda tudo em cerca de 1 minuto.

## Riscos e consequências negativas

- O SQLite não serve para muitos usuários gravando ao mesmo tempo. Para uso real, a troca de banco fica para a 3.0.
- O SQLite guarda valores em dinheiro como número de ponto flutuante. Por isso a soma é feita em `Decimal`, na aplicação (ADR-003).
- É a decisão mais difícil de reverter: trocar o banco ou o framework depois mexe em modelos, rotas e testes.

## Como a decisão é verificada

- O pipeline instala o projeto do zero em Python 3.12 e roda os 95 testes a cada push na `main` e a cada pull request.
- O teste de retomada de 04/12/2026: num clone novo, seguindo só o README, o sistema subiu em 14 segundos. O teste foi feito pela ferramenta de IA, e não por um colega de outra equipe ([A10](../../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M08). O registro está no [roteiro de retomada, seção 9](../03-roteiro-de-retomada.md#9-teste-de-retomada).

## Referências

- SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Cap. 6 (Projeto de arquitetura) e cap. 9 (Evolução de software).
- NYGARD, Michael. *Documenting architecture decisions*. Cognitect Blog, 15 nov. 2011. Formato deste registro.
