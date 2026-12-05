# 07 · Sustentação e encerramento

Critério 7 do Projeto Integrador: release rastreável, README, ADRs, roteiro de retomada, aceite e lições aprendidas. Esta pasta mostra como outra pessoa assume o sistema e como a Release 2.0 foi encerrada.

| # | Arquivo | O que tem |
| --- | --- | --- |
| 1 | [01-documentacao-da-release.md](01-documentacao-da-release.md) | a versão `v2.0.0`: tag, data, o que contém, como conferir, como voltar para uma versão anterior e limitações conhecidas |
| 2 | [02-adrs/](02-adrs/) | as três decisões de arquitetura registradas (Ficha 6) |
| 2.1 | [ADR-001-flask-sqlite-monolito-em-camadas.md](02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md) | manter Flask e SQLite num monólito em três camadas |
| 2.2 | [ADR-002-regras-numa-camada-de-servico.md](02-adrs/ADR-002-regras-numa-camada-de-servico.md) | tirar as regras de negócio das rotas e testá-las sem navegador |
| 2.3 | [ADR-003-saldo-e-atraso-calculados-na-consulta.md](02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md) | calcular saldo e atraso na hora, com soma em `Decimal`, sem coluna nova |
| 3 | [03-roteiro-de-retomada.md](03-roteiro-de-retomada.md) | como subir do zero, configurar, verificar, voltar uma versão, riscos, o teste de retomada de 04/12 e quem sabe o quê |
| 4 | [04-aceite-pendencias-e-licoes.md](04-aceite-pendencias-e-licoes.md) | critérios de aceite e situação, pendências até a defesa e para as próximas versões, e as lições L1 a L5 |

## Também fazem parte da sustentação

- [README.md](../../README.md) da raiz: o que há de novo, instalação, variáveis de ambiente, testes, roteiro da demonstração, limitações conhecidas e uso de IA.
- [CHANGELOG.md](../../CHANGELOG.md): o que mudou em cada versão.
- [Página da release v2.0.0](https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0) no GitHub.
- [A11 · Termo de aceite](../06-gerenciamento-do-projeto/A11-termo-de-aceite.md) e [A12 · Lições aprendidas](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md), na pasta de gestão.
- Fichas do Caderno ligadas a este critério: [Ficha 4](../09-fichas-do-caderno/ficha-04-clinica-de-sustentacao.md) (clínica de sustentação), [Ficha 8](../09-fichas-do-caderno/ficha-08-prontidao-para-release.md) (prontidão para release) e [Ficha 10](../09-fichas-do-caderno/ficha-10-checklist-de-entrega.md) (checklist de entrega).

Quem responde por esta parte na defesa, conforme o [A06](../06-gerenciamento-do-projeto/A06-raci.md): Vitor (release, retomada e README), Matheus (ADRs) e Felipe (aceite e lições aprendidas).
