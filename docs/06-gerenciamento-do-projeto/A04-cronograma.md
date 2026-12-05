# A04 · Cronograma

Dias corridos: sábado e domingo são dias de trabalho do PI. A situação real foi conferida no GitHub em 04/12/2026, à noite; "Em revisão" quer dizer PR aberto com o pipeline verde, esperando o merge.

| ID | Atividade | EAP | Depende de | Responsável | Início | Dias | Fim | Status | Situação real |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Repositório, linha de base v1.0.0 e 22 issues | 4.4 | — | Vitor | 01/12 | 1 | 01/12 | Concluída | 01/12 |
| B | PR 0: ambiente, testes isolados e pipeline (#23) | 4.1, 4.2 | A | Vitor | 02/12 | 1 | 02/12 | Concluída | aberto em 01/12; na main em 03/12 |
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
| N | Teste de retomada com outra equipe | 5.4 | M | Gabriel | 05/12 | 1 | 05/12 | Concluída | 04/12, pela ferramenta num clone novo, não por outra equipe (M08) |
| O | Vídeo de reserva da demonstração | 6.1 | M | Matheus | 05/12 | 1 | 05/12 | Cancelada | saiu do plano em 04/12, à noite (M09) |
| P | Release v2.0.0 e notas de versão | 5.3 | N | Vitor | 05/12 | 1 | 05/12 | Concluída | 04/12, depois da retomada (PR #36) |
| Q | Slides, A09 a A12 e Ficha 10 | 1.2, 1.3, 6.1 | M | Felipe | 05/12 | 1 | 05/12 | Em andamento | slides prontos em 04/12; A09 a A12 na main em 04/12 |
| R | Ensaio com o banco de perguntas | 6.2 | P, Q | Todos | 06/12 | 1 | 06/12 | A fazer | — |
| S | Envio no AVA | 6.3 | R | Felipe | 06/12 | 1 | 06/12 | A fazer | — |
| T | Defesa final (marco) | 6 | R, S | Todos | 07/12 | 1 | 07/12 | A fazer | — |

- **Caminho crítico:** A → B → F → H → J → K → M → N → P → R → T, com folga zero. Também têm folga zero a I (F2), que corre no mesmo dia da J e é exigida pelo merge (M), e a Q (slides, A09 a A12 e Ficha 10), porque o ensaio depende dela. Um atraso nessas atividades consome a reserva do A05; quando ela acaba, corta-se escopo pela linha de corte (R1), nunca a data.
- **Folgas:** BPMN, histórias, UML e plano (C, D, E e G) podem atrasar até o primeiro PR de feature. O envio no AVA (S) tem 1 dia, porque o AVA fecha em 07/12, às 23:59.
- **Marcos no GitHub:** It1 · Planejamento (02/12), It2 · Construção (04/12, com a tag `v2.0.0-rc1`) e It3 · Entrega (05/12, com a tag `v2.0.0`). Marco não é entregável (Sommerville, 2018, p. 641): o marco marca o fim de uma fase; o entregável é o que se entrega nele.

