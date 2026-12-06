# A04 · Cronograma e caminho crítico

O cronograma coloca as entregas da EAP ([A03](A03-eap.md)) em tarefas, de A a T, com dependências, responsável e datas. Logo abaixo da tabela estão o gráfico de barras e o caminho crítico.

**Como ler:**

- O cronograma usa dias corridos: sábado e domingo também são dias de trabalho do PI.
- As colunas Início, Dias e Fim são o plano de 01/12. As colunas Status e Situação real foram conferidas no GitHub em 05/12/2026, às 19h30.
- "Depende de" diz quais tarefas precisam terminar antes. A coluna "EAP" liga cada tarefa ao pacote do A03.

| ID | Atividade | EAP | Depende de | Responsável | Início | Dias | Fim | Status | Situação real |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Repositório, linha de base v1.0.0 e 22 issues | 4.4 | — | Vitor | 01/12 | 1 | 01/12 | Concluída | 01/12 |
| B | PR 0: ambiente, testes isolados e pipeline (#23) | 4.1, 4.2, 4.3 | A | Vitor | 02/12 | 1 | 02/12 | Concluída | aberto em 01/12; na main em 03/12 |
| C | BPMN antes e depois | 2.1 | — | Gabriel | 01/12 | 2 | 02/12 | Concluída | PR #33; na main em 04/12, pelo PR #35 |
| D | Histórias com critérios e MoSCoW | 2.2 | C | Gabriel | 02/12 | 1 | 02/12 | Concluída | issues #25 a #27, 04/12 |
| E | Plano A01 a A08 e Fichas 1, 2 e 9 | 1.1 | — | Felipe | 01/12 | 2 | 02/12 | Concluída | rascunho no doc da proposta em 01/12; Kit no PR #34; na main em 04/12, pelo PR #35 |
| F | Testes de caracterização e regras em camadas (#28) | 3.1 | B | Matheus | 02/12 | 1 | 02/12 | Concluída | PR #28; na main em 04/12 |
| G | UML, modelo de dados e protótipo | 2.3 | D | Gabriel | 02/12 | 2 | 03/12 | Concluída | PR #33, depois dos PRs de feature (L5); na main em 04/12, pelo PR #35 |
| H | F1 Saldo e vigência e defeitos D04, D05, D06 e D13 (#29) | 3.2, 3.5 | F | Matheus | 03/12 | 1 | 03/12 | Concluída | PR #29; na main em 04/12 |
| I | F2 Minhas pendências e D08 em parte (#30) | 3.3 | H | Matheus | 04/12 | 1 | 04/12 | Concluída | PR #30; na main em 04/12, pelo PR #29 |
| J | F3 Alerta de atraso, dados da demo e D18 (#31) | 3.4 | H | Matheus | 04/12 | 1 | 04/12 | Concluída | PR #31; na main em 04/12, pelo PR #29 |
| K | Defeitos de tela (D11, D12, D14, D16) e /health (#32) | 3.5 | J | Vitor | 04/12 | 1 | 04/12 | Concluída | PR #32; na main em 04/12, pelo PR #29 |
| L | ADRs, rastreabilidade, README, retomada e Fichas 3 a 8 (#33) | 2.4, 5.1, 5.2 | H | Gabriel, Matheus e Vitor | 03/12 | 2 | 04/12 | Concluída | PR #33; na main em 04/12, pelo PR #35 |
| M | Merge na main e tag v2.0.0-rc1 | 5.3 | I, J, K, L | Vitor | 04/12 | 1 | 04/12 | Concluída | merges e tag em 04/12, no fim da tarde (M06) |
| N | Teste de retomada com outra equipe | 5.4 | M | Gabriel | 05/12 | 1 | 05/12 | Concluída | 04/12, às 17h51, pela ferramenta de IA num clone novo, a pedido do Vitor, e não por outra equipe (M08). No A11 o item fica "Em parte", porque o modelo pede outra equipe |
| O | Vídeo de reserva da demonstração | 6.1 | M | Matheus | 05/12 | 1 | 05/12 | Cancelada | saiu do plano em 04/12, à noite (M09) |
| P | Release v2.0.0 e notas de versão | 5.3 | N | Vitor | 05/12 | 1 | 05/12 | Concluída | 04/12, às 17h58, depois da retomada (PR #36) |
| Q | Slides, A09 a A12 e Ficha 10 | 1.2, 1.3, 6.1 | M | Felipe | 05/12 | 1 | 05/12 | Concluída | A09 a A12 na main em 04/12; texto dos slides na main em 04/12, às 23h34 (PR #39), e o PDF em 05/12, às 00h56 (PR #42) |
| R | Ensaio com o banco de perguntas | 6.2 | P, Q | Todos | 06/12 | 1 | 06/12 | A fazer | — |
| S | Envio no AVA | 6.3 | R | Felipe | 06/12 | 1 | 06/12 | A fazer | — |
| T | Defesa final (marco) | 6 | R, S | Todos | 07/12 | 1 | 07/12 | A fazer | — |

## Gráfico de barras

Mostra as datas planejadas em 01/12. As barras com vermelho (borda ou fundo) são as tarefas sem folga: o caminho crítico, mais a I, a L, a Q e a S. Cinza quer dizer concluída; as outras ainda não começaram. A tarefa O foi cancelada (M09). A aba A04 da [planilha do Kit](Kit_Artefatos_OS_OFB_2.0.xlsx) traz as mesmas barras, dia a dia.

```mermaid
gantt
    title Release 2.0 · plano de 01/12
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    tickInterval 1day
    todayMarker off
    section Tarefas
    A · Repositório e issues               :crit, done, a, 2026-12-01, 1d
    B · PR 0 ambiente e pipeline           :crit, done, b, 2026-12-02, 1d
    C · BPMN                               :done, c, 2026-12-01, 2d
    D · Histórias e MoSCoW                 :done, d, 2026-12-02, 1d
    E · Plano A01 a A08                    :done, e, 2026-12-01, 2d
    F · Caracterização e camadas           :crit, done, f, 2026-12-02, 1d
    G · UML, dados e protótipo             :done, g, 2026-12-02, 2d
    H · F1 Saldo e vigência                :crit, done, h, 2026-12-03, 1d
    I · F2 Minhas pendências               :crit, done, i, 2026-12-04, 1d
    J · F3 Alerta de atraso                :crit, done, j, 2026-12-04, 1d
    K · Defeitos de tela                   :crit, done, k, 2026-12-04, 1d
    L · ADRs, README e retomada            :crit, done, l, 2026-12-03, 2d
    M · Merge na main e tag rc1            :crit, done, m, 2026-12-04, 1d
    N · Teste de retomada                  :crit, done, n, 2026-12-05, 1d
    O · Vídeo de reserva (cancelada, M09)  :o, 2026-12-05, 1d
    P · Release v2.0.0                     :crit, done, p, 2026-12-05, 1d
    Q · Slides, A09 a A12 e Ficha 10       :crit, done, q, 2026-12-05, 1d
    R · Ensaio                             :crit, r, 2026-12-06, 1d
    S · Envio no AVA                       :crit, s, 2026-12-06, 1d
    T · Defesa final                       :milestone, crit, t, 2026-12-07, 0d
```

## Caminho crítico e folgas

- **Caminho crítico:** A → B → F → H → J → K → M → N → P → R → T, com folga zero. Se uma dessas tarefas atrasa, a defesa atrasa junto.
- **Também sem folga:** a I (F2) e a L (ADRs, README e retomada), que terminam no mesmo dia da K e são exigidas pelo merge (M); a Q (slides, A09 a A12 e Ficha 10), porque o ensaio depende dela; e a S (envio no AVA), porque no cronograma a defesa (T) depende dela. Na vida real a S tem uma sobra fora do cronograma: o AVA só fecha em 07/12, às 23:59.
- **Passagens no mesmo dia:** em oito ligações, a tarefa seguinte começa no mesmo dia em que a anterior termina (B → F, C → D, D → G, H → L, J → K, I, J, K e L → M, N → P e R → S). Como cada uma dessas tarefas leva poucas horas, as duas cabem no mesmo dia. Sem isso, o plano não caberia em sete dias.
- **O que fazer se atrasar:** um atraso nessas tarefas consome a reserva de horas do [A05](A05-estimativas.md). Quando a reserva acaba, corta-se escopo pela linha de corte (R1), nunca a data.
- **Tarefas sem sucessora:** E (plano) e G (UML) não têm nenhuma tarefa depois delas no cronograma. A ideia era terminar as duas antes do primeiro PR de feature (H), mas essa ligação não foi desenhada, então a folga delas não aparece no cálculo. C e D só seguem para a G.
- **Em 05/12, às 19h30:** o caminho crítico está concluído até a P, e a Q também fechou, com o PDF dos slides (PR #42). Faltam o ensaio (R), o envio no AVA (S) e a defesa (T).
- **Em 05/12, à noite (M11):** a R mudou. Os testes do ensaio foram feitos pela ferramenta (a suíte e a demonstração no navegador), e cada integrante ensaia a própria fala sozinho em 06/12. A S passou do Felipe para o Vitor.

## Marcos

No GitHub, os marcos são It1 · Planejamento (02/12), It2 · Construção (04/12, com a tag `v2.0.0-rc1`) e It3 · Entrega (05/12, com a tag `v2.0.0`). O último marco é a defesa final (T), em 07/12.

Marco não é entregável (Sommerville, 2018, p. 641): o marco marca o fim de uma fase; o entregável é o que se entrega nele.
