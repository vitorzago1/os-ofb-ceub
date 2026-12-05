# 10 · Checklist final

Situação de toda a entrega em 04/12/2026, à noite, conferida no repositório. O Felipe confere de novo no ensaio de domingo, 06/12.

- **Concluído:** está no repositório e dá para conferir.
- **Parcial:** existe, mas falta uma parte, ou foi feito de um jeito diferente do que a rubrica descreve. O motivo está ao lado.
- **Pendente:** ainda não aconteceu.

## Checklist de entrega do PI

Os oito itens da seção 6 do enunciado.

| Item do enunciado | Situação | Onde está | Observação |
| --- | --- | --- | --- |
| Repositório único no GitHub com código, pasta `docs/` (diagramas, ADRs, plano de gestão) e README | Concluído | [github.com/vitorzago1/os-ofb-ceub](https://github.com/vitorzago1/os-ofb-ceub), [README](../README.md), [docs](README.md) | Público desde 04/12, à noite. |
| Diagrama do processo em BPMN (Bizagi ou similar) | Concluído | [01-processo-bpmn.md](02-processo-e-requisitos/01-processo-bpmn.md) | Feito em Mermaid, que o GitHub desenha na página, e não no Bizagi. |
| Mapa de requisitos e backlog priorizado (Miro ou similar; Trello ou similar) | Concluído | [mapa de requisitos](02-processo-e-requisitos/02-mapa-de-requisitos.md), [backlog MoSCoW](02-processo-e-requisitos/04-backlog-moscow.md), issues #1 a #22 e #25 a #27 | O mapa é um diagrama Mermaid, não um quadro do Miro. O backlog está no documento e nas issues. |
| Arquitetura, modelo de dados, UML e protótipo de interface | Parcial | [pasta 03](03-projeto-do-sistema/README.md) | Arquitetura, modelo de dados e UML estão completos. As telas são capturas do sistema pronto, não um protótipo feito antes do código (lição L5). |
| Suíte de testes passando no pipeline e defeitos registrados | Concluído | [pasta 05](05-qualidade-e-testes/README.md), aba Actions, issues #1 a #22 | 95 testes e 93% de cobertura, verdes na `main`. Seis issues de defeito já corrigidas continuam abertas no GitHub (ver Pendências). |
| Plano Simplificado de Gerenciamento (A01 a A12) e quadro Kanban atualizado | Parcial | [pasta 06](06-gerenciamento-do-projeto/README.md) | A01 a A12 completos, em planilha e em texto. O quadro é uma foto na aba Kanban da planilha (o "Plano B" do Kit), não um quadro vivo, e ainda não bate com o GitHub em dois pontos ([quadro Kanban](06-gerenciamento-do-projeto/quadro-kanban.md)). |
| Release publicada, roteiro de retomada e lições aprendidas | Concluído | [release v2.0.0](https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0), [roteiro de retomada](07-sustentacao-e-encerramento/03-roteiro-de-retomada.md), [A12](06-gerenciamento-do-projeto/A12-licoes-aprendidas.md) | O teste de retomada foi feito pela ferramenta de IA num clone novo, e não por outra equipe (M08). |
| Fichas do Caderno de Dinâmicas preenchidas (1 a 10) | Parcial | [pasta 09](09-fichas-do-caderno/README.md) | As dez estão preenchidas. As Fichas 1, 2 e 9 têm um aviso **Falta** com o que só os outros integrantes podem dar. |

## Os oito critérios da rubrica

| # | Critério | Peso | Situação | O que já tem | O que falta |
| --- | --- | --- | --- | --- | --- |
| 1 | [Jornada evidenciada](01-jornada-evidenciada/README.md) | 15% | Parcial | Linha do tempo de U1 a U7 e da Release 2.0, com evidência em cada etapa; matriz de rastreabilidade do requisito ao teste | As entregas do Ciclo 1 do Felipe, do Gabriel e do Matheus; a data da aula da U4 e a evidência da U7 |
| 2 | [Processo e requisitos](02-processo-e-requisitos/README.md) | 15% | Concluído | BPMN, mapa de requisitos, histórias F1 a F3 com critérios de aceitação, backlog MoSCoW, modelo de desenvolvimento justificado | O motivo de seis defeitos terem ficado para a 2.1 não está registrado ([backlog](02-processo-e-requisitos/04-backlog-moscow.md)) |
| 3 | [Projeto do sistema](03-projeto-do-sistema/README.md) | 10% | Parcial | Arquitetura justificada pelos ADRs, modelo de dados, diagramas de casos de uso, classes, sequência e estados, telas | O protótipo veio depois do código (L5) |
| 4 | [Ambiente, implementação e versionamento](04-ambiente-implementacao-e-versionamento/README.md) | 15% | Concluído | Tecnologias com versões fixadas, instalação passo a passo, estrutura do código, 13 PRs, tags e releases, pipeline | O teste de "reproduzível por terceiros" foi feito pela ferramenta, não por outra pessoa (M08) |
| 5 | [Qualidade e testes](05-qualidade-e-testes/README.md) | 10% | Concluído | Plano e casos de teste, 95 testes automatizados, 93% de cobertura, pipeline no GitHub Actions, 22 defeitos como issues | Rodar o roteiro da demonstração no notebook da apresentação (06/12); fechar as issues já corrigidas |
| 6 | [Gerenciamento do Projeto Integrador](06-gerenciamento-do-projeto/README.md) | 20% | Parcial | A01 a A12, EAP, cronograma com caminho crítico, RACI, riscos com dono e indicador, burndown e valor agregado, abordagem justificada | Quadro coerente com o repositório: fechar as issues e pôr os PRs #37 e #38 no quadro |
| 7 | [Sustentação e encerramento](07-sustentacao-e-encerramento/README.md) | 5% | Parcial | Release `v2.0.0` rastreável, README, ADR-001 a ADR-003, roteiro de retomada, lições L1 a L5 | O aceite do professor (A11), que só acontece na apresentação |
| 8 | [Apresentação e defesa](08-apresentacao-e-defesa/README.md) | 10% | Pendente | 23 slides, roteiro de 14 min 55 s com a fala de cada um, demonstração, perguntas e respostas, referências com autor e obra | O ensaio (06/12), o PDF dos slides e a apresentação (07/12) |

O roteiro tem cerca de 15 minutos, o tempo que o grupo combinou no Termo de Abertura ([A01](06-gerenciamento-do-projeto/A01-termo-de-abertura.md), restrições). Fica dentro dos 15 a 20 minutos pedidos.

## Fichas do Caderno

| Ficha | Situação | Observação |
| --- | --- | --- |
| [1 · Jornada do Ciclo 1](09-fichas-do-caderno/ficha-01-jornada-do-ciclo-1.md) | Parcial | Só com as entregas do Vitor (M07) |
| [2 · Radar de domínio](09-fichas-do-caderno/ficha-02-radar-de-dominio.md) | Parcial | Níveis avaliados pelo Vitor; cada um confirma o seu no ensaio (M07) |
| [3 · Matriz de rastreabilidade](09-fichas-do-caderno/ficha-03-matriz-de-rastreabilidade.md) | Concluído | |
| [4 · Clínica de sustentação](09-fichas-do-caderno/ficha-04-clinica-de-sustentacao.md) | Concluído | |
| [5 · Leitura orientada](09-fichas-do-caderno/ficha-05-leitura-orientada.md) | Concluído | |
| [6 · Registro de decisão (ADR)](09-fichas-do-caderno/ficha-06-registro-de-decisao-adr.md) | Concluído | |
| [7 · Escopo da evolução](09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md) | Concluído | |
| [8 · Prontidão para release](09-fichas-do-caderno/ficha-08-prontidao-para-release.md) | Concluído | |
| [9 · Acordo de equipe](09-fichas-do-caderno/ficha-09-acordo-de-equipe.md) | Parcial | Falta uma evidência que já exista da contribuição do Felipe e do Gabriel |
| [10 · Checklist de entrega](09-fichas-do-caderno/ficha-10-checklist-de-entrega.md) | Concluído | O Felipe confere de novo no domingo |

## Pendências

**O que o grupo precisa fornecer** (só vocês sabem; não foi preenchido com nada inventado):

1. Entregas do Ciclo 1 do Felipe, do Gabriel e do Matheus no AVA, com a data ([Ficha 1](09-fichas-do-caderno/ficha-01-jornada-do-ciclo-1.md) e [linha do tempo](01-jornada-evidenciada/01-linha-do-tempo.md)).
2. A data da aula da U4 e a atividade da U7 no Ciclo 1 ([linha do tempo](01-jornada-evidenciada/01-linha-do-tempo.md)).
3. A confirmação do nível de cada um no radar ([Ficha 2](09-fichas-do-caderno/ficha-02-radar-de-dominio.md)).
4. Uma evidência da contribuição do Felipe e do Gabriel ([Ficha 9](09-fichas-do-caderno/ficha-09-acordo-de-equipe.md)).
5. O motivo de D09, D10, D17, D19, D20 e D22 terem ficado para a 2.1 ([backlog](02-processo-e-requisitos/04-backlog-moscow.md)) e de três débitos aceitos ([perguntas](08-apresentacao-e-defesa/05-perguntas-e-respostas.md), B7).
6. Como o grupo mostra o critério "grupo coeso" do A01, ou se ele sai da lista ([aceite](07-sustentacao-e-encerramento/04-aceite-pendencias-e-licoes.md)).
7. Referências: a edição do PMBOK citada, onde Vargas (2018) é usado e o capítulo de Dennis, Wixom e Roth sobre normalização ([referências](08-apresentacao-e-defesa/06-referencias.md), [ADR-003](07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md)).

**O que ainda precisa ser feito:**

1. Fechar no GitHub as issues #11, #12, #14, #15, #16, #18, #26 e #27, citando o PR da correção ([registro de defeitos](05-qualidade-e-testes/06-registro-de-defeitos.md)). Responsável: Vitor.
2. Exportar os slides em PDF e salvar como `08-apresentacao-e-defesa/01-slides.pdf`.
3. Ensaio no domingo, 06/12, com o cronômetro e o roteiro da demonstração rodando no notebook da apresentação; anotar o resultado em [03](05-qualidade-e-testes/03-testes-automatizados-e-resultados.md).
4. Conferir no AVA o que a atividade do PI pede e enviar até 07/12, às 23:59 (Felipe).
5. Apresentação e aceite do professor em 07/12; registrar a decisão no [A11](06-gerenciamento-do-projeto/A11-termo-de-aceite.md).
