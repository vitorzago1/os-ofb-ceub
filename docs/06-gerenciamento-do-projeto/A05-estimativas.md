# A05 · Estimativas

Aqui a gente estimou quantas horas de trabalho cada atividade ia levar e conferiu se isso cabia no tempo do grupo. Cada atividade tem três chutes: otimista (O), mais provável (M) e pessimista (P). A técnica PERT junta os três numa estimativa só: E = (O + 4M + P) ÷ 6.

| Atividade | O (h) | M (h) | P (h) | E (h) |
| --- | --- | --- | --- | --- |
| PR 0: ambiente e pipeline | 3 | 5 | 10 | 5,5 |
| Processo, histórias, UML e protótipo | 6 | 10 | 19 | 10,8 |
| Plano A01 a A08 | 4 | 6 | 10 | 6,3 |
| Testes de caracterização | 3 | 5 | 9 | 5,3 |
| Camadas, F1, F2, F3 e defeitos obrigatórios | 11 | 20 | 40 | 21,8 |
| README, roteiro de retomada e release | 3 | 6 | 11 | 6,3 |
| Teste de retomada | 1 | 1,5 | 4 | 1,8 |
| Slides, A11 e A12 | 3 | 4 | 7 | 4,3 |
| Ensaio (4 pessoas) | 6 | 8 | 12 | 8,3 |
| Status diário e reuniões curtas | 8 | 9 | 11 | 9,2 |

A soma dá 79,6 h. Com a contingência de 30% que o Kit pede, vai para 103,5 h. A planilha também traz o desvio-padrão de cada linha, (P − O) ÷ 6, que mostra o tamanho da dúvida.

A capacidade do grupo era de 4 pessoas × 5 h por dia × 5,5 dias = 110 h. Sobram 30,4 h, ou 38% da estimativa, o que fica dentro da faixa de 30% a 50% de reserva sugerida no livro (SOMMERVILLE, 2018).

A gente estimou entre a fase de requisitos e a de projeto. Pelo cone da incerteza, nessa fase o esforço real pode ficar entre 0,67 e 1,5 vez a estimativa, ou seja, de 53 h a 119 h. A ponta de cima passa da capacidade, e por isso a regra foi: se atrasar, corta escopo, não a data.

O status diário e as reuniões são contínuos, então ficam fora do burndown. Sem eles, o escopo do [burndown](A09-status-e-burndown.md) é de 70,4 h. As horas são estimadas, não medidas: o grupo não anotou as horas reais de cada um.

A conta completa, com as fórmulas, está na aba A05 da [planilha do Kit](Kit_Artefatos_OS_OFB_2.0.xlsx).
