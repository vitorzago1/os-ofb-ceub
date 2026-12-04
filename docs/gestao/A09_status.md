# A09 · Status e burndown

Planejado contra feito, dia a dia. Sommerville (2018, seção 23.2.2) pede rever o progresso com frequência e anotar as diferenças em relação ao plano. Situação em 04/12/2026, à tarde.

![Burndown da Release 2.0: horas restantes por dia, linha ideal, trabalho na main e trabalho pronto para revisão](burndown.svg)

## Como é medido

- **Escopo:** as 16 tarefas do [A05](plano.md#a05-estimativas) que têm entrega verificável, somando 70,4 h. As tarefas contínuas, status diário e reuniões, ficam de fora.
- **Linha ideal:** as 70,4 h caindo por igual nos seis dias.
- **Feito:** a tarefa conta no dia em que entrou na `main` por um PR aprovado, que é a definição de pronto da Ficha 7. O que fica fora do repositório conta no dia em que foi publicado.
- **Pronto para revisão:** a tarefa conta no dia em que o PR foi aberto com o pipeline verde. Mostra o trabalho que espera aprovação.
- **Horas estimadas, não medidas:** o grupo não registrou horas reais. Por isso o custo real (CR) e o IDC ficam em branco, e o acompanhamento usa o burndown e o IDP; a rubrica pede "burndown ou valor agregado".

## Status por dia

VP é o valor planejado e VA o valor agregado, os dois acumulados em horas estimadas. IDP = VA ÷ VP.

| Dia | VP (h) | VA (h) | IDP | Restante ideal (h) | Restante feito (h) | Restante pronto (h) | O que aconteceu |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Início | 0,0 | 0,0 | — | 70,4 | 70,4 | 70,4 | Linha de base: 16 tarefas com entrega verificável, 70,4 h (A05). |
| 01/12 | 0,0 | 0,0 | — | 58,7 | 70,4 | 64,9 | Repositório com a linha de base v1.0.0, os 22 defeitos como issues e os marcos It1 a It3. PR 0 aberto com o pipeline verde. |
| 02/12 | 26,9 | 0,0 | 0,00 | 46,9 | 70,4 | 64,9 | Nada entrou na main: o PR 0 esperava revisão. Felipe e Matheus entraram no repositório à noite. |
| 03/12 | 42,0 | 5,5 | 0,13 | 35,2 | 64,9 | 64,9 | Gabriel entrou no repositório. PR 0 na main, com o merge antes da aprovação (L1). O grupo pediu um fluxo de Git mais simples (M02) e passou a execução para a ferramenta de IA (M03). |
| 04/12 | 53,8 | 7,7 | 0,14 | 23,5 | 62,7 | 12,3 | Construção em PRs com o pipeline verde: #28 a #33, abertos entre 08h e 09h, e #34 (gestão e fichas). Histórias F1, F2 e F3 como issues. Nenhum PR aprovado até a tarde (R10); o #34 foi juntado sem aprovação na branch do #33 (L1). |
| 05/12 | 62,1 |  | — | 11,7 |  |  | Planejado: merges, tag v2.0.0-rc1, teste de retomada, vídeo e v2.0.0. |
| 06/12 | 70,4 |  | — | 0,0 |  |  | Planejado: ensaio e envio no AVA. |

## Leitura em 04/12

- **Acima da linha ideal desde o primeiro dia.** O PR 0 ficou pronto em 01/12, mas nada entrou na `main` até 03/12: ele esperava revisão, e os colegas só entraram no repositório na noite de 02/12 (Felipe e Matheus) e na manhã de 03/12 (Gabriel). Em 03/12 o PR 0 entrou, com o merge antes da aprovação (lição L1). Pelo valor planejado, o atraso começa em 02/12, o primeiro dia com entrega prevista (IDP 0,00).
- **A construção alcançou a linha em 04/12.** Entre 08h e 09h saíram os PRs #28 a #33, e depois o #34: o trabalho pronto para revisão caiu de 64,9 h para 12,3 h, abaixo da linha ideal (23,5 h).
- **O gargalo é a aprovação.** O IDP de 0,14 diz que só 14% do valor planejado até hoje está na `main`. A ação é a do risco R10: aprovar e juntar na ordem até sábado de manhã, para sobrar tempo para o teste de retomada.

## Revisão das iterações

**It1 · Planejamento (marco em 02/12).** Planejado: repositório, issues, PR 0, plano e modelos. Feito: repositório, linha de base `v1.0.0` e as 22 issues em 01/12; o PR 0 foi aberto em 01/12 e entrou na `main` em 03/12, um dia depois do marco. O plano ficou como rascunho no documento da proposta e só entrou no Kit em 04/12 ([A10](A10_mudancas.md), M05). Lição: L1.

**It2 · Construção (marco em 04/12).** Planejado: F1, F2, F3, os defeitos Must, a documentação e a tag `v2.0.0-rc1`. Feito: tudo em PRs com o pipeline verde (#28 a #34); a tag espera as aprovações. Lições: L2 a L5, e a L1 de novo (PR #34).

**It3 · Entrega (marco em 05/12).** A fazer: merges, tag `v2.0.0-rc1`, teste de retomada, vídeo de reserva e tag `v2.0.0`. Esta revisão é completada no sábado, junto com o burndown.
