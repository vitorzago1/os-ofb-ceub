# A05 · Estimativas

Para ver se o trabalho cabia no prazo, a gente estimou três cenários para cada tarefa. O é o tempo otimista, M é o mais provável e P é o pessimista. Na conta do PERT, o cenário mais provável pesa quatro vezes. A fórmula é E = (O + 4M + P) ÷ 6.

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

Somando as tarefas, a estimativa deu 79,6 h. Com os 30% de margem do Kit, ficou em 103,5 h. Na planilha, o desvio-padrão ajuda a entender a incerteza de cada tarefa. O cálculo (P − O) ÷ 6 parte da diferença entre as estimativas pessimista e otimista.

A capacidade do grupo era de 4 pessoas × 5 h por dia × 5,5 dias = 110 h. Sobram 30,4 h, ou 38% da estimativa, o que fica dentro da faixa de 30% a 50% de reserva sugerida no livro (SOMMERVILLE, 2018).

Quando fizemos a estimativa, a gente estava entre levantar os requisitos e desenhar o sistema. O cone da incerteza dá uma faixa de 0,67 a 1,5 vez a estimativa nessa fase. Para o grupo, isso dava de 53 h a 119 h. Como 119 h passariam da capacidade disponível, o combinado era reduzir o que entraria na entrega se houvesse atraso e manter a data.

O status diário e as reuniões são contínuos, então ficam fora do burndown. Sem eles, o escopo do [burndown](A09-status-e-burndown.md) é de 70,4 h. As horas são estimadas, não medidas: o grupo não anotou as horas reais de cada um.

A conta completa, com as fórmulas, está na aba A05 da [planilha do Kit](Kit_Artefatos_OS_OFB_2.0.xlsx).
