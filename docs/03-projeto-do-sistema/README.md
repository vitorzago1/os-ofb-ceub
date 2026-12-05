# 03 · Projeto do sistema

Critério 3 do PI: arquitetura justificada, modelo de dados, diagramas UML e protótipo de interface coerentes com os requisitos.

Os requisitos seguidos aqui são as três funcionalidades da Release 2.0 (F1 saldo e vigência, F2 minhas pendências, F3 alerta de atraso) e as regras RN-01 a RN-05, que estão na [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md). Cada arquivo diz qual regra cada parte atende.

| # | Arquivo | O que tem |
| --- | --- | --- |
| 1 | [01-arquitetura.md](01-arquitetura.md) | as três camadas do sistema e por que escolhemos essa arquitetura (ADR-001 a ADR-003) |
| 2 | [02-modelo-de-dados.md](02-modelo-de-dados.md) | as 5 tabelas do banco (diagrama ER) e os valores calculados na consulta |
| 3 | [03-uml-casos-de-uso.md](03-uml-casos-de-uso.md) | quem usa o sistema e para quê, com os três casos novos da 2.0 |
| 4 | [04-uml-classes.md](04-uml-classes.md) | as classes do `models.py` e os módulos de regras `services.py` e `workflow.py` |
| 5 | [05-uml-sequencia.md](05-uml-sequencia.md) | o passo a passo da emissão de uma OS/OFB com a validação de saldo (F1) |
| 6 | [06-uml-maquina-de-estados.md](06-uml-maquina-de-estados.md) | os 12 status da OS/OFB e as 3 voltas da esteira |
| 7 | [07-prototipo-de-interface.md](07-prototipo-de-interface.md) | as telas da 2.0, capturadas do sistema pronto |
| — | [telas/](telas/) | as 7 imagens usadas no arquivo 7 |

Os diagramas estão escritos em Mermaid, um formato de texto que o GitHub desenha direto na página. Assim eles ficam no repositório, junto com o código, e cada mudança aparece no histórico do Git.

**Aviso (lição [L5](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md)):** os diagramas e as telas foram feitos depois dos PRs de código, e não antes, como pedia a EAP. Eles conferem com o código, mas serviram para documentar, não para guiar a construção.
