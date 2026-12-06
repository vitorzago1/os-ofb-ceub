# A09 · Status, burndown e valor agregado

Aqui a gente acompanha se o projeto está no rumo. A rubrica pede burndown ou valor agregado, e a gente fez os dois, um dia por linha, porque o projeto todo durou uma semana.

![Burndown da Release 2.0: horas restantes por dia, com a linha ideal, o trabalho já na main e o trabalho com PR aberto](burndown.svg)

O gráfico parte de 70,4 h, que são as horas das [estimativas](A05-estimativas.md) sem as atividades contínuas (status e reuniões). A linha ideal cai por igual até 06/12. Uma atividade conta como feita no dia em que entra na main por um PR com o pipeline verde. A linha de PR aberto mostra o que já estava pronto, mas ainda esperava o merge.

| Dia | VP (h) | VA (h) | IDP | Leitura |
| --- | --- | --- | --- | --- |
| 01/12 | 0,0 | 0,0 | | |
| 02/12 | 26,9 | 0,0 | 0,00 | Atrasado |
| 03/12 | 42,0 | 5,5 | 0,13 | Atrasado |
| 04/12 | 53,8 | 62,1 | 1,15 | No prazo |
| 05/12 | 62,1 | 62,1 | 1,00 | No prazo |
| 06/12 | 70,4 | | | |

VP é o valor planejado e VA é o valor agregado, os dois acumulados em horas estimadas. O VP vem do plano de 01/12. O IDP é VA ÷ VP: abaixo de 1,00, o projeto está atrasado.

De 01 a 03/12 a gente ficou atrás do plano, porque o PR #23 esperava revisão e só entrou na main em 03/12. Em 04/12 toda a construção entrou na main e o restante caiu para 8,3 h. O IDP passou de 1 porque coisas planejadas para 05/12 já estavam prontas. Em 05/12 o VA e o VP empatam e o projeto está no plano; os PRs desse dia só acertaram documentos que já contavam como feitos.

O grupo não anotou as horas reais, então o custo real e o IDC aparecem como "não medido" na aba A09 da [planilha do Kit](Kit_Artefatos_OS_OFB_2.0.xlsx). A linha de 06/12 fica sem VA porque ninguém vai anotar as horas do ensaio individual.

Ainda falta: o ensaio individual de cada um, as 8,3 h que sobram no burndown.
