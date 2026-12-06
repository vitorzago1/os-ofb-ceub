# Modelo de desenvolvimento: abordagem híbrida

O Projeto Integrador usou uma abordagem híbrida. As datas e os marcos foram fixados e planejados com antecedência. O trabalho de cada dia foi puxado de um quadro Kanban, com um pull request por tarefa, e só entrou na `main` com o pipeline verde.

## Por que híbrida

A data não podia mudar: a apresentação é em 07/12, e o envio no AVA fecha no mesmo dia, às 23h59. Para o trabalho, eram seis dias, de 01 a 06/12 ([A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md), restrições).

Por isso o grupo separou o projeto em duas partes:

- **O que é fixo foi planejado:** Termo de Abertura, EAP, cronograma com caminho crítico, estimativas com reserva e os marcos das três iterações.
- **O que muda todo dia ficou no Kanban:** o trabalho de cada dia é puxado do quadro, com limite de itens em andamento.

É a abordagem híbrida de Sommerville (2018, seção 23.2): plano para o que é fixo e agilidade no dia a dia. Ela junta os dois lados estudados na Unidade 2 do Ciclo 1, os processos dirigidos a plano e o desenvolvimento ágil (Sommerville, 2018, cap. 2 e 3).

**O que não usamos:** sprints. Sprints não cabem em seis dias.

## Como funcionou na prática

| Parte | Como funcionou | Evidência |
| --- | --- | --- |
| Plano · marcos | It1 · Planejamento (02/12), It2 · Construção (04/12, com a tag `v2.0.0-rc1`) e It3 · Entrega (05/12, com a tag `v2.0.0`), mais o ensaio (06/12) e a defesa (07/12). | [A04](../06-gerenciamento-do-projeto/A04-cronograma.md); [marcos no GitHub](https://github.com/vitorzago1/os-ofb-ceub/milestones?state=all) |
| Plano · trabalho e prazo | EAP por entregas, cronograma com caminho crítico e estimativas PERT com reserva de 38% sobre a estimativa. Se atrasar, corta-se escopo, nunca a data (risco R1). | [A03](../06-gerenciamento-do-projeto/A03-eap.md), [A04](../06-gerenciamento-do-projeto/A04-cronograma.md), [A05](../06-gerenciamento-do-projeto/A05-estimativas.md), [A07](../06-gerenciamento-do-projeto/A07-riscos.md) |
| Dia a dia · quadro Kanban | Colunas A fazer, Fazendo, Em revisão e Feito. No máximo 2 itens em "Fazendo" por pessoa (M01) e 2 em "Em revisão". | aba Kanban do [Kit de Artefatos](../06-gerenciamento-do-projeto/Kit_Artefatos_OS_OFB_2.0.xlsx); [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M01 |
| Dia a dia · um PR por tarefa | Cada tarefa virou um pull request: #28 (camadas e testes de caracterização), #29 (F1), #30 (F2), #31 (F3), #32 (defeitos de tela) e #33 (documentação). | [pull requests](https://github.com/vitorzago1/os-ofb-ceub/pulls?q=is%3Apr) |
| Dia a dia · pipeline como porta de entrada | Todo PR roda a suíte de testes no GitHub Actions, e o merge na `main` só acontece com o pipeline verde (M06). | [Actions](https://github.com/vitorzago1/os-ofb-ceub/actions); [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M06 |
| Dia a dia · acompanhamento | O acordo de equipe prevê uma reunião curta por dia. O status (A09) mostra planejado contra feito, e toda mudança de escopo ou de processo passa pelo A10. | [Ficha 9](../09-fichas-do-caderno/ficha-09-acordo-de-equipe.md), [A09](../06-gerenciamento-do-projeto/A09-status-e-burndown.md), [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md) |

Usar o pipeline como condição do merge segue a orientação de verificar antes do check-in e nunca quebrar a construção do sistema (Sommerville, 2018, seção 24.4, citada na aba Kanban do Kit).

## Definição de pronto

Uma tarefa está pronta quando (Ficha 7):

1. o código entrou na `main` por um PR com o pipeline verde (até 04/12, também com a aprovação de outro integrante; ver M06 abaixo);
2. os testes da mudança passam no pipeline e entram na matriz de rastreabilidade, de preferência com o código da regra ou do defeito no nome;
3. a suíte que já existia continua verde;
4. a documentação (README, rastreabilidade) foi atualizada no mesmo PR.

## O que mudou durante o projeto

A abordagem híbrida deixou o processo mudar sem mexer na data. Cada mudança está no [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md):

- **03/12, M02:** o fluxo de Git ficou mais simples para o grupo (PR #24).
- **03/12, M03:** as mudanças passaram a ser feitas com a ferramenta de IA (Claude Code), pela conta do GitHub do Vitor. O grupo continuou decidindo o tema, as regras e as prioridades.
- **04/12, M06:** depois de PRs juntados sem aprovação (lição L1), o grupo passou a usar só a conta do Vitor. Como o GitHub não deixa o autor aprovar o próprio PR, a aprovação de outro integrante saiu da definição de pronto; a conferência passou a ser o pipeline e o ensaio, em que cada um explica a sua parte.
- **04/12, M09:** o vídeo de reserva da demonstração saiu do plano.

O plano também absorveu os atrasos e os adiantamentos: o PR 0 entrou na `main` um dia depois do marco It1, a construção inteira entrou em 04/12, e a It3 foi adiantada para o mesmo dia. Em 04/12, o burndown estava em 8,3 h restantes, abaixo da linha ideal, com IDP 1,15 ([A09](../06-gerenciamento-do-projeto/A09-status-e-burndown.md)). A data da defesa não mudou.

Referências: SOMMERVILLE (2018), cap. 2 e 3 (processos de software e desenvolvimento ágil), seção 23.2 (desenvolvimento dirigido por plano) e seção 24.4 (qualidade e desenvolvimento ágil).
