# A04 · Cronograma e caminho crítico

O cronograma junta os pacotes da EAP em dez blocos, com o que cada um precisa esperar e as datas do plano de 01/12. A gente contou dias corridos, porque sábado e domingo também foram dias de trabalho do PI.

| ID | Bloco | Depende de | Datas (plano) | Quem acompanha |
| --- | --- | --- | --- | --- |
| A | Repositório, issues e pipeline (PR #23) | nada | 01 e 02/12 | Vitor |
| B | Processo, histórias, UML e protótipo | nada | 01 a 03/12 | Gabriel |
| C | Plano A01 a A08 | nada | 01 e 02/12 | Felipe |
| D | Testes de caracterização | A | 02/12 | Matheus |
| E | Camadas, F1, F2, F3 e defeitos (PRs #28 a #32) | D | 02 a 04/12 | Matheus |
| F | ADRs, README e roteiro de retomada | A | 03 e 04/12 | Matheus e Vitor |
| G | Merge na main, teste de retomada e release v2.0.0 | E e F | 04 e 05/12 | Vitor |
| H | Slides, A09 a A12 e Ficha 10 | G | 05/12 | Felipe |
| I | Ensaio e envio no AVA | G e H | 06/12 | Todos |
| J | Defesa final (marco) | I | 07/12 | Todos |

No cronograma do grupo, o caminho crítico é A, D, E, G, H, I e J. As bordas em laranja destacam esse caminho. O ensaio e o envio (I) dependem dos slides e dos documentos A09 a A12 (H). No plano, H termina em 05/12 e I começa em 06/12, sem folga entre eles. As barras cinza são os blocos já feitos.

Os blocos de A a H estão concluídos; I e J ainda vão acontecer. Na vida real, o PR #23 só entrou na main em 03/12, um dia depois do plano, e toda a construção entrou em 04/12, junto com a tag v2.0.0-rc1. A v2.0.0 saiu no mesmo dia, adiantada.

```mermaid
gantt
    title Release 2.0, plano de 01/12
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    tickInterval 1day
    todayMarker off
    section Blocos
    A Repositório e pipeline       :crit, done, a, 2026-12-01, 2d
    B Processo, histórias e UML    :done, b, 2026-12-01, 3d
    C Plano A01 a A08              :done, c, 2026-12-01, 2d
    D Caracterização               :crit, done, d, 2026-12-02, 1d
    E Camadas, F1, F2 e F3         :crit, done, e, 2026-12-02, 3d
    F ADRs, README e retomada      :done, f, 2026-12-03, 2d
    G Merge, retomada e release    :crit, done, g, 2026-12-04, 2d
    H Slides e A09 a A12           :crit, done, h, 2026-12-05, 1d
    I Ensaio e envio no AVA        :crit, i, 2026-12-06, 1d
    J Defesa final                 :milestone, crit, j, 2026-12-07, 0d
```

Os marcos foram Planejamento (02/12), Construção com a v2.0.0-rc1 (04/12), Entrega com a v2.0.0 (05/12) e a defesa (07/12). Marco não é entregável: ele marca o fim de uma fase, e o entregável é o que se entrega nele (SOMMERVILLE, 2018).

Se algum bloco do caminho crítico atrasar, ele come a reserva de horas das [estimativas](A05-estimativas.md). Quando a reserva acaba, a gente corta escopo, e não a data. A aba A04 da [planilha do Kit](Kit_Artefatos_OS_OFB_2.0.xlsx) tem as mesmas barras, dia a dia.

A defesa (J) aconteceu em 07/12, com os quatro. O envio no AVA é individual, cada um pela própria conta, até 07/12.
