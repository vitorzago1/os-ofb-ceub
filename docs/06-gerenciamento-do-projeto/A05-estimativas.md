# A05 · Estimativas

Quanto esforço cada tarefa deve levar, em horas de trabalho, e se isso cabe no tempo que o grupo tem. Estas horas são a base do burndown do [A09](A09-status-e-burndown.md).

**Como ler:** cada tarefa tem três estimativas: otimista (O), mais provável (M) e pessimista (P). A técnica PERT junta as três numa só:

- estimativa E = (O + 4M + P) ÷ 6;
- desvio-padrão = (P − O) ÷ 6, que mostra o tamanho da dúvida;
- a última coluna soma a contingência de 30% que o Kit pede.

| Tarefa | O | M | P | E (h) | Desvio (h) | Com 30% (h) | Observação |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PR 0: ambiente, ruff, conftest e pipeline | 3 | 5 | 10 | 5,5 | 1,17 | 7,2 | Pessimista alto: máquinas diferentes (R4) |
| Testes de caracterização | 3 | 5 | 9 | 5,3 | 1,00 | 6,9 | Antes de mexer no app.py (R6) |
| Regras em camadas | 2 | 4 | 8 | 4,3 | 1,00 | 5,6 |  |
| F1 Saldo e vigência | 3 | 5 | 10 | 5,5 | 1,17 | 7,2 | Regra com dinheiro: testes de valor-limite |
| F2 Minhas pendências | 2 | 4 | 8 | 4,3 | 1,00 | 5,6 |  |
| F3 Alerta de atraso | 2 | 3 | 6 | 3,3 | 0,67 | 4,3 |  |
| Defeitos Must D04, D05, D06 e D08 | 2 | 4 | 8 | 4,3 | 1,00 | 5,6 | Na prática: D01, D02 e D07 entraram no PR 0 (tarefa B); D03 a D06 e D13, com a F1 (H); o D08, em parte, com a F2 (I) |
| BPMN antes e depois | 2 | 3 | 6 | 3,3 | 0,67 | 4,3 |  |
| Histórias, critérios e MoSCoW | 1 | 2 | 4 | 2,2 | 0,50 | 2,9 |  |
| UML, modelo de dados e protótipo | 3 | 5 | 9 | 5,3 | 1,00 | 6,9 |  |
| Plano A01 a A08 | 4 | 6 | 10 | 6,3 | 1,00 | 8,2 |  |
| Status diário (A09) | 2 | 3 | 5 | 3,2 | 0,50 | 4,2 | Contínua: fora do burndown |
| README, retomada, Fichas 4 e 8 | 2 | 4 | 7 | 4,2 | 0,83 | 5,5 |  |
| Release e vídeo da demo | 1 | 2 | 4 | 2,2 | 0,50 | 2,9 | Fechou com a release de 04/12; o vídeo saiu do escopo (M09) |
| Teste de retomada | 1 | 1,5 | 4 | 1,8 | 0,50 | 2,3 | Dependia de um colega de outra equipe; foi feito pela ferramenta (M08) |
| A11, A12 e slides | 3 | 4 | 7 | 4,3 | 0,67 | 5,6 |  |
| Ensaio, 4 pessoas | 6 | 8 | 12 | 8,3 | 1,00 | 10,8 |  |
| Reuniões diárias, 4 pessoas × 15 min × 6 dias | 6 | 6 | 6 | 6,0 | 0,00 | 7,8 | Contínua: fora do burndown |
| **Total** |  |  |  | **79,6** |  | **103,8** |  |

As tarefas A (repositório e issues) e K (defeitos de tela) do [A04](A04-cronograma.md) não têm linha nesta tabela e ficam fora do escopo do burndown: o tempo delas saiu da reserva.

## Capacidade e reserva

- **Capacidade:** 4 pessoas × 5 h por dia × 5,5 dias = 110 h. O A01 fala em seis dias (01 a 06/12), mas o plano de 01/12 já usava 5,5 e não anotou o motivo. Com 6 dias inteiros, a capacidade seria 120 h. Mantivemos o número do plano, que é o mais conservador.
- **Estimativa:** 79,6 h. Com a contingência de 30%, 103,5 h (79,6 × 1,3). A soma da coluna "Com 30%" dá 103,8 h porque cada linha já vem arredondada. Nos dois casos, cabe na capacidade.
- **Reserva:** 110 − 79,6 = 30,4 h, que é 38% da estimativa. Fica dentro da faixa de 30% a 50% de Sommerville (2018, p. 640).

## Cone da incerteza

As estimativas foram feitas entre a fase de requisitos e a de projeto. Pela Fig. 23.9 de Sommerville (2018), nessa fase o esforço real pode ficar entre 0,67 e 1,5 vez a estimativa: de 53 h a 119 h. A ponta de cima passa da capacidade (110 h), e é por isso que existe a linha de corte do risco R1 ([A07](A07-riscos.md)): se atrasar, corta-se escopo, não a data.
