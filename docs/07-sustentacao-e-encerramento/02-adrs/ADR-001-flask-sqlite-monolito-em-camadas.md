# ADR-001: manter Flask + SQLite num monólito em camadas

Aceita em 01/12/2026. É a decisão da Ficha 6.

## Contexto

A Release 2.0 parte do código que o professor entregou (tag `v1.0.0`): Flask, Flask-SQLAlchemy e SQLite, tudo num processo só. A gente tinha seis dias, está no 2º semestre e precisava evoluir o sistema, não reescrever. O volume de dados é o de uma demonstração: dezenas de contratos e ordens e poucos usuários ao mesmo tempo.

A pergunta era: vale trocar de framework, de banco ou de arquitetura antes de fazer a F1, a F2 e a F3?

## Decisão

Manter o Flask, o SQLite e o monólito, organizado em três camadas:

- Apresentação: `app.py` (rotas), `templates/` e `forms.py`. Recebe o pedido, valida o formulário e mostra a tela.
- Regras de negócio: `workflow.py` e `services.py`. Esteira, saldo, vigência e atraso (ver o ADR-002).
- Dados: `models.py`. Tabelas e relacionamentos.

A gente queria deixar o sistema mais fácil de manter. No capítulo 6 de Engenharia de software (2018), Sommerville explica que as decisões de arquitetura têm consequências grandes e que, em camadas, dá para mexer numa parte sem reescrever as outras. No capítulo 9, ele explica por que evoluir um sistema que ainda atende costuma custar menos e dar menos risco do que trocar tudo.

Para o formato do ADR, a gente seguiu Documenting Architecture Decisions, de Michael Nygard (2011).

## Alternativas

1. Trocar para Django ou FastAPI. Descartada: reescreveria rotas, formulários e testes no meio do ciclo, sem ganho para o problema.
2. Trocar o SQLite pelo PostgreSQL. Descartada: precisaria de um servidor de banco em cada máquina e no pipeline, e o volume não justifica.
3. Separar em API e front-end. Descartada: dobra o número de partes para instalar e testar.

## Consequências

Pontos bons:

- Nenhuma migração de dados nem de framework, e os 3 testes originais continuam valendo.
- Qualquer máquina com Python 3.12 sobe o sistema com `pip install` e um comando. O banco é um arquivo.
- O pipeline instala tudo do zero e roda os testes em cerca de 1 minuto. O teste de retomada de 04/12, rodado com o Claude em um clone novo, subiu o sistema em 14 segundos ([roteiro de retomada](../01-roteiro-de-retomada.md)).

Pontos de atenção:

- O SQLite não serve para muitos usuários gravando ao mesmo tempo. Para uso real, a troca do banco fica para a 3.0.
- O SQLite guarda dinheiro como número de ponto flutuante, por isso a soma é feita em `Decimal` na aplicação (ADR-003).
- É a decisão mais difícil de desfazer: trocar o banco ou o framework depois mexe em modelos, rotas e testes.

## Referências

SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Cap. 6 (Projeto de arquitetura) e cap. 9 (Evolução de software).

NYGARD, Michael. *Documenting architecture decisions*. Cognitect Blog, 15 nov. 2011. Formato deste registro.
