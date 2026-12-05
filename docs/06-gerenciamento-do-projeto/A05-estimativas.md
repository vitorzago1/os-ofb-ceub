# A05 · Estimativas

PERT de três pontos, em horas de trabalho: E = (O + 4M + P) ÷ 6, e desvio-padrão = (P − O) ÷ 6. A última coluna soma a contingência de 30% do Kit.

| Tarefa | O | M | P | E (h) | Desvio (h) | Com 30% (h) | Observação |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PR 0: ambiente, ruff, conftest e pipeline | 3 | 5 | 10 | 5,5 | 1,17 | 7,2 | Pessimista alto: máquinas diferentes (R4) |
| Testes de caracterização | 3 | 5 | 9 | 5,3 | 1,00 | 6,9 | Antes de mexer no app.py (R6) |
| Regras em camadas | 2 | 4 | 8 | 4,3 | 1,00 | 5,6 |  |
| F1 Saldo e vigência | 3 | 5 | 10 | 5,5 | 1,17 | 7,2 | Regra com dinheiro: testes de valor-limite |
| F2 Minhas pendências | 2 | 4 | 8 | 4,3 | 1,00 | 5,6 |  |
| F3 Alerta de atraso | 2 | 3 | 6 | 3,3 | 0,67 | 4,3 |  |
| Defeitos Must D04, D05, D06 e D08 | 2 | 4 | 8 | 4,3 | 1,00 | 5,6 |  |
| BPMN antes e depois | 2 | 3 | 6 | 3,3 | 0,67 | 4,3 |  |
| Histórias, critérios e MoSCoW | 1 | 2 | 4 | 2,2 | 0,50 | 2,9 |  |
| UML, modelo de dados e protótipo | 3 | 5 | 9 | 5,3 | 1,00 | 6,9 |  |
| Plano A01 a A08 | 4 | 6 | 10 | 6,3 | 1,00 | 8,2 |  |
| Status diário (A09) | 2 | 3 | 5 | 3,2 | 0,50 | 4,2 | Contínua: fora do burndown |
| README, retomada, Fichas 4 e 8 | 2 | 4 | 7 | 4,2 | 0,83 | 5,5 |  |
| Release e vídeo da demo | 1 | 2 | 4 | 2,2 | 0,50 | 2,9 | Fecha com a release de 04/12; o vídeo saiu do escopo (M09) |
| Teste de retomada | 1 | 1,5 | 4 | 1,8 | 0,50 | 2,3 | Depende de um colega de outra equipe; feito pela ferramenta (M08) |
| A11, A12 e slides | 3 | 4 | 7 | 4,3 | 0,67 | 5,6 |  |
| Ensaio, 4 pessoas | 6 | 8 | 12 | 8,3 | 1,00 | 10,8 |  |
| Reuniões diárias, 4 pessoas × 15 min × 6 dias | 6 | 6 | 6 | 6,0 | 0,00 | 7,8 | Contínua: fora do burndown |
| **Total** |  |  |  | **79,6** |  | **103,8** |  |

**Capacidade e reserva.** 4 pessoas × 5 h por dia × 5,5 dias = 110 h. A estimativa é de 79,6 h e, com a contingência de 30%, de 103,5 h, que ainda cabe na capacidade. A reserva de 30,4 h é 38% da estimativa, dentro da faixa de 30% a 50% de Sommerville (2018, p. 640).

**Cone da incerteza.** O grupo estimou entre os requisitos e o projeto. Pela Fig. 23.9, a faixa realista ia de 0,67 a 1,5 vez a estimativa: de 53 h a 119 h. Por isso existe a linha de corte.

