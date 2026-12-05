# Ficha 10: checklist de entrega

Fechamento do Ciclo 1 e condição de partida do Ciclo 2. Responsável: Felipe. Situação em 04/12/2026, à noite; o Felipe confere de novo no domingo, antes do envio no AVA.

| # | Item do Caderno | Situação | Evidência |
| --- | --- | --- | --- |
| 1 | Jornada do Ciclo 1 reconstruída com evidências localizáveis | Feito, com as entregas do Vitor; as dos outros não foram levantadas (M07) | [Ficha 1](ficha-01-jornada-do-ciclo-1.md) |
| 2 | Radar de domínio técnico preenchido com honestidade | Feito pelo Vitor; cada integrante confirma o próprio nível no ensaio (M07) | [Ficha 2](ficha-02-radar-de-dominio.md) |
| 3 | Requisitos críticos conectados aos testes que os protegem | Feito | [rastreabilidade.md](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md) (Ficha 3) |
| 4 | Lacunas de sustentação identificadas e priorizadas | Feito | [Ficha 4](ficha-04-clinica-de-sustentacao.md) |
| 5 | Leitura orientada vinculada a uma decisão real do projeto | Feito | [Ficha 5](ficha-05-leitura-orientada.md) |
| 6 | ADR redigida, com alternativa descartada e justificativa | Feito | [ADR-001 a ADR-003](../07-sustentacao-e-encerramento/02-adrs/) (Ficha 6) |
| 7 | Escopo da evolução priorizado por MoSCoW e limitado | Feito | [Ficha 7](ficha-07-escopo-da-evolucao.md) |
| 8 | Plano inicial de release preenchido, com responsáveis | Feito | [Ficha 8](ficha-08-prontidao-para-release.md) e [retomada.md](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md) |
| 9 | Responsabilidades e marcos pactuados pela equipe | Feito | [Ficha 9](ficha-09-acordo-de-equipe.md) e [A06](../06-gerenciamento-do-projeto/A06-raci.md) |
| 10 | Repositório atualizado e aplicação executando sem erro | Feito: a 2.0 está na `main` desde 04/12, com a tag `v2.0.0-rc1`, e a aplicação sobe num clone novo (ensaio de 04/12) | [retomada, seção 9](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#9-teste-de-retomada) |
| 11 | Suíte automatizada verde e pipeline verificável | Feito: 95 testes e 93% de cobertura, verdes na `main` | aba Actions do repositório |
| 12 | Próxima ação, responsável e prazo definidos | Feito | abaixo |

## Checklist de entrega do PI

| Entrega | Onde está | Situação |
| --- | --- | --- |
| Repositório com `docs/` (diagramas, ADRs, plano de gestão) e README | [README](../../README.md) e [docs](../) | Feito |
| BPMN do processo | [processo-bpmn.md](../02-processo-e-requisitos/01-processo-bpmn.md) | Feito |
| Mapa de requisitos e backlog priorizado | issues #25 a #27, [Ficha 7](ficha-07-escopo-da-evolucao.md) e [rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md) | Feito |
| Arquitetura, modelo de dados, UML e protótipo | [docs/diagramas](../03-projeto-do-sistema/README.md) | Feito; desenhados depois do código (lição L5) |
| Suíte no pipeline e defeitos registrados | GitHub Actions; issues #1 a #22 | Feito |
| Plano A01 a A12 e quadro Kanban atualizado | [docs/gestao](../06-gerenciamento-do-projeto/README.md) | Feito; o quadro é a aba Kanban do Kit |
| Release, retomada e lições | tags, [retomada, seção 9](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#9-teste-de-retomada) e [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md) | Feito: lições, retomada e tag `v2.0.0` em 04/12; a retomada foi feita pela ferramenta, e não por outra equipe (M08) |
| Fichas 1 a 10 | [docs/fichas](README.md) | Feito |

## Pacote do AVA

O Felipe envia até 07/12, às 23:59:

- Link do repositório: https://github.com/vitorzago1/os-ofb-ceub
- Link da release: https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0
- Slides em PDF, exportados da apresentação.
- Kit de Artefatos preenchido: [Kit_Artefatos_OS_OFB_2.0.xlsx](../06-gerenciamento-do-projeto/Kit_Artefatos_OS_OFB_2.0.xlsx)
- Nome dos arquivos e identificação do grupo no padrão que o AVA pedir.

O repositório está público desde 04/12, à noite (o Vitor mudou a visibilidade depois da retomada), então o professor abre os dois links sem convite.

## Próxima ação

**Próxima ação da equipe:** ensaiar e enviar no AVA. O vídeo de reserva saiu do plano ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M09): se a demonstração falhar, o Matheus segue pelas telas do slide de Plano B. Se der tempo, repetir o teste de retomada com um colega de outra equipe (M08).

**Responsável:** Felipe conduz o ensaio e envia no AVA. O repositório já está público (Vitor, 04/12).

**Prazo:** ensaio no domingo, 06/12; envio no AVA até 07/12, às 23:59.

**Link do repositório:** https://github.com/vitorzago1/os-ofb-ceub

Critério de encerramento do Caderno: a equipe não precisa ter resolvido tudo, mas precisa mostrar que entende o estado atual do sistema, escolheu um incremento coerente e sabe qual evidência vai produzir, citando o autor de cada escolha.
