# Quadro Kanban · foto de 05/12/2026

O quadro mostra em que coluna estava cada tarefa da Release 2.0 em 05/12, às 19h30. Ele é a aba **Kanban** da [planilha do Kit](Kit_Artefatos_OS_OFB_2.0.xlsx), passada para texto para ler direto no GitHub, com o link da evidência de cada card.

**O que este quadro é, e o que não é.** É uma foto guardada na planilha, no modelo "Quadro Kanban em planilha (Plano B)" que o próprio Kit oferece. Não é um quadro vivo no Trello ou no GitHub Projects (a rubrica aceita essas ferramentas "ou similar"): ele não se atualiza sozinho. A aba foi preenchida de uma vez em 04/12, junto com o resto do Kit, com a ferramenta de IA ([A10](A10-registro-de-mudancas.md), M05), e depois só foi atualizada junto com outros PRs de documentação (o último antes desta foto foi o #41, logo depois da meia-noite de 05/12). Ela não foi atualizada dia a dia. Por isso mostra a situação do momento, e não o histórico de cada dia. O histórico dia a dia está no [A09](A09-status-e-burndown.md) e nas datas dos PRs, das issues e das tags no GitHub.

## Regras do quadro

- **Colunas:** A fazer → Fazendo → Em revisão → Feito.
- **Em revisão:** PR aberto com o pipeline verde, esperando o merge.
- **Feito:** entrou na `main` por um PR com o pipeline verde (definição de pronto da Ficha 7; até 04/12 ela pedia também a aprovação de outro integrante, ver M06). O que fica fora do repositório conta como feito quando é publicado.
- **Limite de WIP (itens em andamento):** no máximo 2 itens em "Fazendo" e 2 em "Em revisão", contando a coluna inteira, como no modelo do Kit. É isso que a fórmula da planilha confere. No plano de 01/12, o grupo tinha combinado 2 por pessoa em "Fazendo" (M01); o limite do modelo é mais rígido, e a foto cumpre os dois.
- **De onde vêm os cards:** dos PRs e das issues do repositório (nota da aba Kanban). A letra na coluna "Tarefa" liga o card ao cronograma ([A04](A04-cronograma.md)).

## O quadro em 05/12, às 19h30

| A fazer | Fazendo | Em revisão | Feito |
| --- | --- | --- | --- |
| 2 cards | 1 card | nenhum | 14 cards |

**Limite de WIP:** 1 item em "Fazendo" e nenhum em "Em revisão": dentro do limite.

### A fazer

| Card | Tarefa | Evidência |
| --- | --- | --- |
| Ensaio com o banco de perguntas (todos) | R | Ainda não há: planejado para 06/12 |
| Envio no AVA (Felipe) | S | Ainda não há: planejado para 06/12 |

### Fazendo

| Card | Tarefa | Evidência |
| --- | --- | --- |
| Revisão final dos documentos e dos slides (Vitor, com a ferramenta de IA) | fora do cronograma | Ainda não há: mudanças locais, sem PR aberto |

### Em revisão

Nenhum card: não havia PR aberto em 05/12, às 19h30.

### Feito

| Card | Tarefa | Evidência |
| --- | --- | --- |
| Repositório, v1.0.0 e 22 issues (01/12) | A | Tag [v1.0.0](https://github.com/vitorzago1/os-ofb-ceub/tree/v1.0.0) e issues [#1](https://github.com/vitorzago1/os-ofb-ceub/issues/1) a [#22](https://github.com/vitorzago1/os-ofb-ceub/issues/22) |
| PR #23 · ambiente e pipeline (03/12) | B | [PR #23](https://github.com/vitorzago1/os-ofb-ceub/pull/23) |
| Histórias F1, F2 e F3: issues #25 a #27 (04/12) | D | Issues [#25](https://github.com/vitorzago1/os-ofb-ceub/issues/25), [#26](https://github.com/vitorzago1/os-ofb-ceub/issues/26) e [#27](https://github.com/vitorzago1/os-ofb-ceub/issues/27) |
| Slides e roteiro: publicados fora do repositório em 04/12; texto no PR #39 (04/12) e PDF no PR #42 (05/12) | Q | [PR #39](https://github.com/vitorzago1/os-ofb-ceub/pull/39) e [PR #42](https://github.com/vitorzago1/os-ofb-ceub/pull/42) |
| PRs #24, #28 e #29 · fluxo de Git, camadas, F1, F2, F3 e defeitos (04/12) | F, H, I, J e K | [PR #24](https://github.com/vitorzago1/os-ofb-ceub/pull/24), [PR #28](https://github.com/vitorzago1/os-ofb-ceub/pull/28) e [PR #29](https://github.com/vitorzago1/os-ofb-ceub/pull/29). F2, F3 e os defeitos de tela ([#30](https://github.com/vitorzago1/os-ofb-ceub/pull/30), [#31](https://github.com/vitorzago1/os-ofb-ceub/pull/31) e [#32](https://github.com/vitorzago1/os-ofb-ceub/pull/32)) chegaram à `main` pelo PR #29 |
| PR #35 · documentação, gestão e fichas (04/12) | C, E, G e L | [PR #35](https://github.com/vitorzago1/os-ofb-ceub/pull/35), que levou à `main` o conteúdo dos PRs [#33](https://github.com/vitorzago1/os-ofb-ceub/pull/33) e [#34](https://github.com/vitorzago1/os-ofb-ceub/pull/34) |
| Tag v2.0.0-rc1 (04/12) | M | [Release v2.0.0-rc1](https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0-rc1) |
| Teste de retomada num clone novo, pela ferramenta (04/12, M08) | N | [Roteiro de retomada, seção 9](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#9-teste-de-retomada) e [PR #36](https://github.com/vitorzago1/os-ofb-ceub/pull/36) |
| PR #36 e tag v2.0.0 (04/12) | P | [PR #36](https://github.com/vitorzago1/os-ofb-ceub/pull/36) e [release v2.0.0](https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0) |
| PR #37 · Ficha 10 com o repositório público (04/12) | Q, em parte | [PR #37](https://github.com/vitorzago1/os-ofb-ceub/pull/37) |
| PR #38 · vídeo de reserva fora do plano, M09 (04/12) | Q, em parte (A10 e burndown) | [PR #38](https://github.com/vitorzago1/os-ofb-ceub/pull/38) |
| PR #39 · docs/ organizada pelos 8 critérios do PI (04/12) | fora do cronograma | [PR #39](https://github.com/vitorzago1/os-ofb-ceub/pull/39) |
| PR #40 · issues fechadas e documentos acertados (04/12) | fora do cronograma | [PR #40](https://github.com/vitorzago1/os-ofb-ceub/pull/40) |
| PR #41 · pendências que não dependiam do grupo (05/12) | fora do cronograma | [PR #41](https://github.com/vitorzago1/os-ofb-ceub/pull/41) |

A tarefa O (vídeo de reserva) não aparece no quadro: saiu do plano em 04/12 (M09).

## Quadro e GitHub: o que não bate

Conferido no GitHub em 05/12, às 19h30:

- **Issues que ficaram abertas com o código já na `main` (fechadas depois):** F2 ([#26](https://github.com/vitorzago1/os-ofb-ceub/issues/26)), F3 ([#27](https://github.com/vitorzago1/os-ofb-ceub/issues/27)) e os defeitos D11, D12, D14, D15, D16 e D18 ([#11](https://github.com/vitorzago1/os-ofb-ceub/issues/11), [#12](https://github.com/vitorzago1/os-ofb-ceub/issues/12), [#14](https://github.com/vitorzago1/os-ofb-ceub/issues/14), [#15](https://github.com/vitorzago1/os-ofb-ceub/issues/15), [#16](https://github.com/vitorzago1/os-ofb-ceub/issues/16) e [#18](https://github.com/vitorzago1/os-ofb-ceub/issues/18)). Os PRs #30, #31 e #32 dizem "Closes" para essas issues, mas foram juntados nas branches da pilha, e não na `main` (L1). O GitHub só fecha a issue sozinho quando o PR entra na branch principal, por isso elas ficaram abertas. Foram fechadas à mão em 04/12, às 23:38, e agora batem com o quadro. A issue [#8](https://github.com/vitorzago1/os-ofb-ceub/issues/8) (D08) continua aberta de propósito (M04).
- **PRs #37 a #42:** os PRs #37 a #40 entraram na `main` em 04/12, à noite, e os #41 e #42 em 05/12, às 00h23 e às 00h56. Os cards dos #37 a #40 entraram no quadro pelo PR #41; os do #41 e do #42 (este junto com o card dos slides), nesta atualização. Os PRs #39, #40 e #41 não têm tarefa no cronograma: reorganizaram e acertaram a documentação depois do plano.
- **A revisão final que trouxe esta atualização** está em "Fazendo", sem número de PR: a foto foi tirada antes de o PR ser aberto. Ela virou o PR #43, aberto em 05/12, à noite.
- **Ensaio e envio depois da foto (M11):** o card do ensaio deixou de ser "todos": os testes foram feitos pela ferramenta em 05/12, à noite, e cada um ensaia a própria fala sozinho. O card do envio no AVA passou do Felipe para o Vitor.
