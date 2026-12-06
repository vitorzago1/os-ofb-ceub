# 10 · Checklist final

Situação de toda a entrega em 05/12/2026, às 19h30, conferida no repositório e revista à noite com as mudanças M10 e M11 ([A10](06-gerenciamento-do-projeto/A10-registro-de-mudancas.md)).

- **Concluído:** está no repositório e dá para conferir.
- **Parcial:** existe, mas falta uma parte, ou foi feito de um jeito diferente do que a rubrica descreve. O motivo está ao lado.
- **Pendente:** ainda não aconteceu.

## Checklist de entrega do PI

Os oito itens da seção 6 do enunciado.

| Item do enunciado | Situação | Onde está | Observação |
| --- | --- | --- | --- |
| Repositório único no GitHub com código, pasta `docs/` (diagramas, ADRs, plano de gestão) e README | Concluído | [github.com/vitorzago1/os-ofb-ceub](https://github.com/vitorzago1/os-ofb-ceub), [README](../README.md), [docs](README.md) | Público desde 04/12, à noite. |
| Diagrama do processo em BPMN (Bizagi ou similar) | Concluído | [01-processo-bpmn.md](02-processo-e-requisitos/01-processo-bpmn.md) | Desenhado na notação BPMN 2.0 (pool, raias, gateway exclusivo com X, evento de tempo de borda não interruptivo e eventos de link), com o processo completo em duas partes, antes (as-is) e depois (to-be) da 2.0. As figuras são SVG geradas pelo script `docs/02-processo-e-requisitos/bpmn/gerar_bpmn.py`, que fica versionado no repositório, e não no Bizagi. |
| Mapa de requisitos e backlog priorizado (Miro ou similar; Trello ou similar) | Concluído | [mapa de requisitos](02-processo-e-requisitos/02-mapa-de-requisitos.md), [backlog MoSCoW](02-processo-e-requisitos/04-backlog-moscow.md), issues #1 a #22 e #25 a #27 | O mapa é um diagrama Mermaid, não um quadro do Miro. O backlog está no documento e nas issues. |
| Arquitetura, modelo de dados, UML e protótipo de interface | Parcial | [pasta 03](03-projeto-do-sistema/README.md) | Arquitetura, modelo de dados e UML estão completos. As telas são capturas do sistema pronto, não um protótipo feito antes do código (lição L5). |
| Suíte de testes passando no pipeline e defeitos registrados | Concluído | [pasta 05](05-qualidade-e-testes/README.md), aba Actions, issues #1 a #22 | 95 testes e 93% de cobertura, verdes na `main`. No GitHub ficam abertas só as 8 issues que vão para a 2.1 e a 3.0. |
| Plano Simplificado de Gerenciamento (A01 a A12) e quadro Kanban atualizado | Parcial | [pasta 06](06-gerenciamento-do-projeto/README.md) | A01 a A12 completos, em planilha e em texto. O quadro é uma foto na aba Kanban da planilha (o "Plano B" do Kit), não um quadro vivo. A foto de 05/12 tem os cards até o PR #42 ([quadro Kanban](06-gerenciamento-do-projeto/quadro-kanban.md)). |
| Release publicada, roteiro de retomada e lições aprendidas | Concluído | [release v2.0.0](https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0), [roteiro de retomada](07-sustentacao-e-encerramento/03-roteiro-de-retomada.md), [A12](06-gerenciamento-do-projeto/A12-licoes-aprendidas.md) | O teste de retomada foi feito pela ferramenta de IA num clone novo, e não por outra equipe (M08). |
| Fichas do Caderno de Dinâmicas preenchidas (1 a 10) | Parcial | [pasta 09](09-fichas-do-caderno/README.md) | As dez estão preenchidas. As Fichas 1, 2 e 9 têm um aviso **Falta** com o que só os outros integrantes podem dar. |

## Os oito critérios da rubrica

| # | Critério | Peso | Situação | O que já tem | O que falta |
| --- | --- | --- | --- | --- | --- |
| 1 | [Jornada evidenciada](01-jornada-evidenciada/README.md) | 15% | Parcial | Linha do tempo de U1 a U7 e da Release 2.0, com evidência em cada etapa; matriz de rastreabilidade do requisito ao teste | As entregas do Ciclo 1 do Felipe, do Gabriel e do Matheus; a data da aula da U4 e a evidência da U7 |
| 2 | [Processo e requisitos](02-processo-e-requisitos/README.md) | 15% | Concluído | BPMN, mapa de requisitos, histórias F1 a F3 com critérios de aceitação, backlog MoSCoW com o motivo dos defeitos adiados, modelo de desenvolvimento justificado | Nada |
| 3 | [Projeto do sistema](03-projeto-do-sistema/README.md) | 10% | Parcial | Arquitetura justificada pelos ADRs, modelo de dados, diagramas de casos de uso, classes, sequência e estados, telas | O protótipo veio depois do código (L5) |
| 4 | [Ambiente, implementação e versionamento](04-ambiente-implementacao-e-versionamento/README.md) | 15% | Concluído | Tecnologias com versões fixadas, instalação passo a passo, estrutura do código, 17 PRs (#23, #24 e #28 a #42), tags e releases, pipeline | O teste de "reproduzível por terceiros" foi feito pela ferramenta, não por outra pessoa (M08) |
| 5 | [Qualidade e testes](05-qualidade-e-testes/README.md) | 10% | Concluído | Plano e casos de teste, 95 testes automatizados, 93% de cobertura, pipeline no GitHub Actions, 22 defeitos como issues | Se a apresentação usar outro notebook, rodar nele a preparação da demonstração. No Mac do Vitor, os cinco passos passaram em 05/12 (M11) |
| 6 | [Gerenciamento do Projeto Integrador](06-gerenciamento-do-projeto/README.md) | 20% | Parcial | A01 a A12, EAP, cronograma com caminho crítico, RACI, riscos com dono e indicador, burndown e valor agregado, abordagem justificada | O quadro é uma foto na planilha (o "Plano B" do Kit), não um quadro vivo |
| 7 | [Sustentação e encerramento](07-sustentacao-e-encerramento/README.md) | 5% | Parcial | Release `v2.0.0` rastreável, README, ADR-001 a ADR-003, roteiro de retomada, lições L1 a L5 | O aceite do professor (A11), que só acontece na apresentação |
| 8 | [Apresentação e defesa](08-apresentacao-e-defesa/README.md) | 10% | Pendente | 27 slides (24 para falar e 3 de apoio), também em [PDF](08-apresentacao-e-defesa/01-slides.pdf), roteiro de 17 min 35 s com a fala de cada um, demonstração, perguntas e respostas, referências com autor e obra | O ensaio (06/12) e a apresentação (07/12) |

O roteiro tem cerca de 17 minutos e meio (17 min 35 s, somando o tempo de cada slide). O Termo de Abertura ([A01](06-gerenciamento-do-projeto/A01-termo-de-abertura.md), restrições) previa 15 minutos; o tempo cresceu na revisão dos slides de 05/12 e continua dentro dos 15 a 20 minutos pedidos no enunciado. Como o ensaio é individual (M11), o tempo total não é medido em conjunto: cada um cronometra a própria parte pelo tempo do roteiro.

## Fichas do Caderno

| Ficha | Situação | Observação |
| --- | --- | --- |
| [1 · Jornada do Ciclo 1](09-fichas-do-caderno/ficha-01-jornada-do-ciclo-1.md) | Parcial | Só com as entregas do Vitor (M07) |
| [2 · Radar de domínio](09-fichas-do-caderno/ficha-02-radar-de-dominio.md) | Parcial | Níveis avaliados pelo Vitor; cada um confirma o seu por mensagem (M07 e M11) |
| [3 · Matriz de rastreabilidade](09-fichas-do-caderno/ficha-03-matriz-de-rastreabilidade.md) | Concluído | |
| [4 · Clínica de sustentação](09-fichas-do-caderno/ficha-04-clinica-de-sustentacao.md) | Concluído | |
| [5 · Leitura orientada](09-fichas-do-caderno/ficha-05-leitura-orientada.md) | Concluído | |
| [6 · Registro de decisão (ADR)](09-fichas-do-caderno/ficha-06-registro-de-decisao-adr.md) | Concluído | |
| [7 · Escopo da evolução](09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md) | Concluído | |
| [8 · Prontidão para release](09-fichas-do-caderno/ficha-08-prontidao-para-release.md) | Concluído | |
| [9 · Acordo de equipe](09-fichas-do-caderno/ficha-09-acordo-de-equipe.md) | Parcial | Falta uma evidência que já exista da contribuição do Felipe |
| [10 · Checklist de entrega](09-fichas-do-caderno/ficha-10-checklist-de-entrega.md) | Concluído | O Felipe confere de novo no domingo |

## Pendências

**O que o grupo precisa fornecer** (só vocês sabem; não foi preenchido com nada inventado):

1. Entregas do Ciclo 1 do Felipe, do Gabriel e do Matheus no AVA, com a data ([Ficha 1](09-fichas-do-caderno/ficha-01-jornada-do-ciclo-1.md) e [linha do tempo](01-jornada-evidenciada/01-linha-do-tempo.md)).
2. A data da aula da U4 e a atividade da U7 no Ciclo 1 ([linha do tempo](01-jornada-evidenciada/01-linha-do-tempo.md)).
3. A confirmação do nível de cada um no radar ([Ficha 2](09-fichas-do-caderno/ficha-02-radar-de-dominio.md)).
4. Uma evidência que já exista da contribuição do Felipe, como uma mensagem, um arquivo ou uma versão do plano com data ([Ficha 9](09-fichas-do-caderno/ficha-09-acordo-de-equipe.md)).

Resolvidos logo depois da meia-noite de 05/12 (PR #41, 00h23), a partir do plano de 01/12 e do histórico do GitHub: o motivo dos defeitos adiados ([backlog](02-processo-e-requisitos/04-backlog-moscow.md)) e dos três débitos ([perguntas](08-apresentacao-e-defesa/05-perguntas-e-respostas.md), B7); o critério "grupo coeso", que vira a arguição individual de 07/12 ([aceite](07-sustentacao-e-encerramento/04-aceite-pendencias-e-licoes.md)); as referências que faltavam, com o PMBOK, o uso de Vargas (2018) e o capítulo de Dennis, Wixom e Roth ([referências](08-apresentacao-e-defesa/06-referencias.md)); a evidência do Gabriel na Ficha 9 (os merges dos PRs #30, #31, #32 e #34); e o quadro Kanban com os PRs #37 a #40. Em 05/12, os slides foram salvos em PDF ([01-slides.pdf](08-apresentacao-e-defesa/01-slides.pdf), PR #42), e o A04, o A09 e o quadro foram atualizados com esses dois PRs.

**O que ainda precisa ser feito:**

1. Ensaio individual no domingo, 06/12: cada integrante ensaia a própria fala sozinho, pelo [roteiro](08-apresentacao-e-defesa/02-roteiro-de-apresentacao.md) (M11). Os testes já foram feitos pela ferramenta em 05/12, à noite, no Mac do Vitor: 95 testes passaram, com 93% de cobertura, e os cinco passos da demonstração deram o resultado esperado ([03](05-qualidade-e-testes/03-testes-automatizados-e-resultados.md)).
2. Data da apresentação: não há como falar com o professor antes da defesa. O plano é apresentar os quatro juntos em 07/12; se o professor pedir para seguir o sorteio de 10/11, o Felipe, o Gabriel e o Matheus apresentam a própria parte em 14/12 ([A10](06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M10; [A07](06-gerenciamento-do-projeto/A07-riscos.md), R8).
3. Conferir no AVA o que a atividade do PI pede e enviar até 07/12, às 23:59, pela conta do Vitor (M11). Se o AVA pedir o envio de cada integrante, cada um envia o mesmo pacote.
4. No dia, antes de apresentar, apagar o banco e rodar o seed de novo. Depois da defesa, registrar a decisão do professor no [A11](06-gerenciamento-do-projeto/A11-termo-de-aceite.md).
