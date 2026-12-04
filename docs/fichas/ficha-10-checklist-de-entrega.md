# Ficha 10: checklist de entrega

Fechamento do Ciclo 1 e condição de partida do Ciclo 2. Responsável: Felipe. Situação em 04/12/2026, à tarde; o Felipe confere de novo no domingo, antes do envio no AVA.

| # | Item do Caderno | Situação | Evidência |
| --- | --- | --- | --- |
| 1 | Jornada do Ciclo 1 reconstruída com evidências localizáveis | Feito; faltam as entregas do Felipe, do Gabriel e do Matheus | [Ficha 1](ficha-01-jornada-do-ciclo-1.md) |
| 2 | Radar de domínio técnico preenchido com honestidade | Feito; cada integrante confere o próprio nível | [Ficha 2](ficha-02-radar-de-dominio.md) |
| 3 | Requisitos críticos conectados aos testes que os protegem | Feito | [rastreabilidade.md](../rastreabilidade.md) (Ficha 3) |
| 4 | Lacunas de sustentação identificadas e priorizadas | Feito | [Ficha 4](ficha-04-clinica-de-sustentacao.md) |
| 5 | Leitura orientada vinculada a uma decisão real do projeto | Feito | [Ficha 5](ficha-05-leitura-orientada.md) |
| 6 | ADR redigida, com alternativa descartada e justificativa | Feito | [ADR-001 a ADR-003](../adr/) (Ficha 6) |
| 7 | Escopo da evolução priorizado por MoSCoW e limitado | Feito | [Ficha 7](ficha-07-escopo-da-evolucao.md) |
| 8 | Plano inicial de release preenchido, com responsáveis | Feito | [Ficha 8](ficha-08-prontidao-para-release.md) e [retomada.md](../retomada.md) |
| 9 | Responsabilidades e marcos pactuados pela equipe | Feito | [Ficha 9](ficha-09-acordo-de-equipe.md) e [A06](../gestao/plano.md#a06-responsabilidades) |
| 10 | Repositório atualizado e aplicação executando sem erro | Em parte: a aplicação sobe num clone novo (ensaio de 04/12), mas a 2.0 só chega à `main` depois das aprovações | [retomada, seção 9](../retomada.md#9-teste-de-retomada) |
| 11 | Suíte automatizada verde e pipeline verificável | Feito nos PRs: 95 testes e 93% de cobertura | aba Actions do repositório |
| 12 | Próxima ação, responsável e prazo definidos | Feito | abaixo |

## Checklist de entrega do PI

| Entrega | Onde está | Situação |
| --- | --- | --- |
| Repositório com `docs/` (diagramas, ADRs, plano de gestão) e README | [README](../../README.md) e [docs](../) | Feito nos PRs |
| BPMN do processo | [processo-bpmn.md](../diagramas/processo-bpmn.md) | Feito |
| Mapa de requisitos e backlog priorizado | issues #25 a #27, [Ficha 7](ficha-07-escopo-da-evolucao.md) e [rastreabilidade](../rastreabilidade.md) | Feito |
| Arquitetura, modelo de dados, UML e protótipo | [docs/diagramas](../diagramas/) | Feito; desenhados depois do código (lição L5) |
| Suíte no pipeline e defeitos registrados | GitHub Actions; issues #1 a #22 | Feito |
| Plano A01 a A12 e quadro Kanban atualizado | [docs/gestao](../gestao/README.md) | Feito; o quadro é a aba Kanban do Kit |
| Release, retomada e lições | tags, [retomada, seção 9](../retomada.md#9-teste-de-retomada) e [A12](../gestao/A12_licoes.md) | Lições feitas; release e retomada no sábado |
| Fichas 1 a 10 | [docs/fichas](README.md) | Feito |

## Pacote do AVA

O Felipe envia até 07/12, às 23:59:

- Link do repositório: https://github.com/vitorzago1/os-ofb-ceub
- Link da release, depois de sábado: https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0
- Slides em PDF, exportados da apresentação.
- Kit de Artefatos preenchido: [Kit_Artefatos_OS_OFB_2.0.xlsx](../gestao/Kit_Artefatos_OS_OFB_2.0.xlsx)
- Nome dos arquivos e identificação do grupo no padrão que o AVA pedir.

Antes do envio: o repositório é privado, então o professor precisa receber acesso.

## Próxima ação

**Próxima ação da equipe:** aprovar e juntar os PRs na ordem (#24 e #28 a #33; o #34 já está dentro do #33), gerar a tag `v2.0.0-rc1` e fazer o teste de retomada com um colega de outra equipe.

**Responsável:** Felipe acompanha; Matheus e Gabriel aprovam; Vitor faz os merges e a tag; Gabriel organiza a retomada.

**Prazo:** sábado, 05/12. As aprovações até as 10h (risco R10); a retomada e a tag `v2.0.0` no mesmo dia.

**Link do repositório:** https://github.com/vitorzago1/os-ofb-ceub

Critério de encerramento do Caderno: a equipe não precisa ter resolvido tudo, mas precisa mostrar que entende o estado atual do sistema, escolheu um incremento coerente e sabe qual evidência vai produzir, citando o autor de cada escolha.
