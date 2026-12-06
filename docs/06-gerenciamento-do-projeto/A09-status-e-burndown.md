# A09 · Status, burndown e valor agregado

Mostra se o projeto está no rumo: o planejado contra o feito, dia a dia. Sommerville (2018, seção 23.2.2) pede rever o progresso com frequência e anotar as diferenças em relação ao plano. Situação em 05/12/2026, às 19h30: o dia 05/12 ainda está em andamento, por isso aparece como parcial.

![Burndown da Release 2.0: horas restantes por dia, linha ideal, trabalho na main e trabalho com PR aberto](burndown.svg)

## Como é medido

- **Escopo:** as 16 tarefas do [A05](A05-estimativas.md) que têm entrega verificável, somando 70,4 h. As tarefas contínuas (status diário e reuniões) ficam de fora.
- **Linha ideal:** as 70,4 h caindo por igual nos seis dias.
- **Feito:** a tarefa conta no dia em que entrou na `main` por um PR com o pipeline verde. Essa é a definição de pronto da Ficha 7; até 04/12 ela pedia também a aprovação de outro integrante (ver M06). O que fica fora do repositório conta no dia em que foi publicado. Foi o caso dos slides: publicados fora do repositório em 04/12, eles contam nesse dia; o texto entrou na `main` em 04/12, às 23h34 (PR #39), e o PDF em 05/12, às 00h56 (PR #42), quando a tarefa Q do [A04](A04-cronograma.md) foi fechada.
- **PR aberto:** a tarefa conta no dia em que o PR foi aberto com o pipeline verde. Mostra o trabalho que esperava o merge.
- **Horas estimadas, não medidas:** o grupo não registrou horas reais. Por isso o custo real (CR), o IDC e a variação de custo aparecem como "não medido", e o acompanhamento usa o burndown e o IDP. A rubrica pede "burndown ou valor agregado".
- **Uma linha por dia:** o modelo do Kit tem uma linha por semana. O nosso projeto durou uma semana (01 a 07/12), então cada linha da coluna "Semana" é o fim de um dia.

## Valor agregado por dia

As colunas são as do modelo do Kit. VP é o valor planejado e VA o valor agregado (o que foi feito), os dois acumulados em horas estimadas. IDP = VA ÷ VP e IDC = VA ÷ CR: abaixo de 1,00, o desvio é desfavorável. A variação de prazo é VA − VP, e a de custo seria VA − CR. A leitura segue a regra da planilha: "No prazo" quando VA ≥ VP.

| Semana (um dia por linha) | VP · valor planejado (h) | VA · valor agregado (h) | CR · custo real (h) | IDP | IDC | Variação de prazo (h) | Variação de custo (h) | Leitura |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Início | 0,0 | 0,0 | não medido | — | não medido | 0,0 | não medido | — |
| 01/12 | 0,0 | 0,0 | não medido | — | não medido | 0,0 | não medido | — |
| 02/12 | 26,9 | 0,0 | não medido | 0,00 | não medido | −26,9 | não medido | Atrasado |
| 03/12 | 42,0 | 5,5 | não medido | 0,13 | não medido | −36,5 | não medido | Atrasado |
| 04/12 | 53,8 | 62,1 | não medido | 1,15 | não medido | +8,3 | não medido | No prazo |
| 05/12 (parcial, até 19h30) | 62,1 | 62,1 | não medido | 1,00 | não medido | 0,0 | não medido | No prazo |
| 06/12 | 70,4 |  |  |  |  |  |  |  |

A linha de 06/12 fica em branco: o ensaio passou a ser individual, e ninguém vai anotar as horas de cada um (M11).

## Burndown por dia

Horas que ainda faltam, em três linhas: a ideal, a do trabalho já na `main` (feito) e a do trabalho com PR aberto.

| Dia | Restante ideal (h) | Restante feito (h) | Restante com PR aberto (h) | O que aconteceu |
| --- | --- | --- | --- | --- |
| Início | 70,4 | 70,4 | 70,4 | Linha de base: 16 tarefas com entrega verificável, 70,4 h (A05). |
| 01/12 | 58,7 | 70,4 | 64,9 | Repositório com a linha de base v1.0.0, os 22 defeitos como issues e os marcos It1 a It3. PR 0 aberto com o pipeline verde. |
| 02/12 | 46,9 | 70,4 | 64,9 | Nada entrou na main: o PR 0 esperava revisão. Felipe e Matheus entraram no repositório à noite. |
| 03/12 | 35,2 | 64,9 | 64,9 | Gabriel entrou no repositório. PR 0 na main, com o merge antes da aprovação (L1). O grupo pediu um fluxo de Git mais simples (M02) e passou a execução para a ferramenta de IA (M03). |
| 04/12 | 23,5 | 8,3 | 8,3 | Construção em PRs com o pipeline verde: #28 a #33, abertos entre 08h e 09h, e #34 (gestão e fichas). Histórias F1, F2 e F3 como issues. Nenhum PR aprovado (R10); entre 15h38 e 15h40, os PRs #30 a #34 foram juntados sem aprovação nas branches da pilha (L1). O grupo passou a usar só a conta do Vitor (M06), e no fim da tarde tudo entrou na main (#24, #28, #29 e #35), com a tag v2.0.0-rc1. Ainda no fim da tarde (17h51–17h58), teste de retomada pela ferramenta num clone novo (M08) e tag v2.0.0. À noite, o vídeo de reserva saiu do plano (M09, PR #38), a `docs/` foi reorganizada pelos oito critérios, já com o texto dos slides (PR #39, 23h34), e as issues já corrigidas foram fechadas (PR #40, 23h43). |
| 05/12 (parcial) | 11,7 | 8,3 | 8,3 | Planejado para o dia: teste de retomada (N), release (P) e slides, A11 e A12 (Q), 8,3 h; os três já estavam feitos em 04/12. Entraram na main o PR #41 (00h23, pendências que não dependiam do grupo) e o PR #42 (00h56, slides em PDF). A revisão final dos documentos e dos slides está em andamento, ainda fora da main. |
| 06/12 | 0,0 |  |  | Planejado: ensaio individual, cada um com a própria fala (M11), e envio no AVA pelo Vitor. Os testes do ensaio foram feitos em 05/12, à noite, pela ferramenta. |

## Leitura em 04/12 e 05/12

- **Acima da linha ideal de 01/12 a 03/12.** O PR 0 ficou pronto em 01/12, mas nada entrou na `main` até 03/12: ele esperava revisão, e os colegas só entraram no repositório na noite de 02/12 (Felipe e Matheus) e na manhã de 03/12 (Gabriel). Em 03/12 o PR 0 entrou, com o merge antes da aprovação (lição L1). Pelo valor planejado, o atraso começa em 02/12, o primeiro dia com entrega prevista (IDP 0,00).
- **A construção alcançou a linha em 04/12.** Entre 08h e 09h saíram os PRs #28 a #33, e depois o #34. O trabalho com PR aberto caiu de 64,9 h para 12,3 h, abaixo da linha ideal (23,5 h).
- **O gargalo foi a aprovação.** Até a tarde nenhum PR tinha sido aprovado (R10), e entre 15h38 e 15h40 os PRs #30 a #34 foram juntados sem aprovação nas branches da pilha (L1). Com a M06, o Vitor juntou tudo na `main` no fim da tarde, e o feito caiu para 12,3 h.
- **No fim da tarde, o feito chegou a 8,3 h.** Entre 17h51 e 17h58 vieram o teste de retomada, feito pela ferramenta (M08), e a tag `v2.0.0`. A tarefa "Release e vídeo da demo" fechou com a release, porque o vídeo saiu do escopo (M09). O IDP do dia ficou em 1,15 porque A11, A12, os slides, a retomada e a release, planejados para 05/12, já estavam prontos. Só falta o ensaio.
- **Em 05/12, VA igual ao VP.** O que estava planejado para o dia já tinha sido feito, então o IDP cai para 1,00 sem nenhum atraso: o projeto está no plano. Os PRs #41 e #42 não mudam as horas, porque acertam documentos que já contavam como feitos.

## Revisão das iterações

**It1 · Planejamento (marco em 02/12).** Planejado: repositório, issues, PR 0, plano e modelos. Feito: repositório, linha de base `v1.0.0` e as 22 issues em 01/12. O PR 0 foi aberto em 01/12 e entrou na `main` em 03/12, um dia depois do marco. O plano ficou como rascunho no documento da proposta e só entrou no Kit em 04/12 ([A10](A10-registro-de-mudancas.md), M05). Lição: L1.

**It2 · Construção (marco em 04/12).** Planejado: F1, F2, F3, os defeitos Must, a documentação e a tag `v2.0.0-rc1`. Feito: tudo entrou na `main` em 04/12, no fim da tarde, e a tag `v2.0.0-rc1` saiu no dia do marco. Lições: L2 a L5, e a L1 de novo (PRs #30 a #34).

**It3 · Entrega (marco em 05/12).** Adiantado para 04/12: o teste de retomada, feito pela ferramenta num clone novo e não por outra equipe (M08), e a tag `v2.0.0`. O vídeo de reserva saiu do plano (M09). Em 05/12, os slides entraram em PDF (PR #42). Falta só o ensaio, no domingo.
