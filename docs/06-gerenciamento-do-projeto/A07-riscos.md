# A07 · Registro de riscos

Os riscos do projeto, cada um com dono (o responsável por vigiar e agir) e indicador (o sinal combinado de que o risco está acontecendo). Depois da tabela vem a situação de cada risco em 05/12.

**Como ler:**

- Cada risco é escrito como causa → evento → efeito.
- Exposição = probabilidade (P) × efeito (E), de 1 a 3 cada. 6 ou mais é alto; de 3 a 5, médio; abaixo de 3, baixo.
- Classes (projeto, produto, negócio) e tipos seguem Sommerville (2018, p. 610 e Fig. 22.3); estratégias e indicadores, as Fig. 22.5 e 22.6.

| ID | Risco: causa → evento → efeito | Classe · tipo | P × E | Nível | Estratégia e ação | Dono | Indicador |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Seis dias de prazo → tarefas atrasam → entrega incompleta no domingo | Projeto · Estimativa | 3 × 3 = 9 | Alto | Minimizar: reserva de horas do A05 e linha de corte: se atrasar, corta-se escopo, não a data (Sommerville, 23.4) | Felipe | Horas restantes no A09 acima da linha ideal por um dia |
| R2 | Demonstração falha no dia → apresentação sem sistema → perde a nota da defesa | Projeto · Tecnologia | 2 × 3 = 6 | Alto | Contingência: Plano B no fim dos slides, com 7 capturas da demonstração, sistema no notebook da apresentação e dados de demonstração gerados a partir do dia | Vitor | Teste de retomada falha |
| R3 | Integrante indisponível → frente parada → gargalo | Projeto · Pessoas | 2 × 3 = 6 | Alto | Minimizar: pares de apoio (Felipe e Gabriel, Matheus e Vitor) e tudo no repositório | Felipe | Card parado mais de um dia em "Fazendo" |
| R4 | Máquinas diferentes (Windows, macOS, Python 3.9) → "funciona na minha máquina" → horas perdidas | Projeto · Ferramentas | 3 × 2 = 6 | Alto | Evitar: Python 3.12 fixo, tzdata no Windows e README testado do zero | Vitor | Alguém sem rodar os testes até o fim de qua 02 |
| R5 | Pedidos de "só mais uma tela" → escopo cresce → atraso | Projeto · Requisitos | 2 × 2 = 4 | Médio | Evitar: toda mudança passa pelo A10 e só entra trocando por outro item | Felipe | Mais de duas solicitações no A10 |
| R6 | Refatorar o app.py → quebra o que funcionava → retrabalho | Produto · Tecnologia | 2 × 2 = 4 | Médio | Minimizar: testes de caracterização antes de refatorar; PR só entra com o pipeline verde | Vitor | Pipeline vermelho na main |
| R7 | Arguição individual → alguém não domina a frente que não fez → perde nota | Negócio · Pessoas | 3 × 2 = 6 | Alto | Minimizar: colas no roteiro, banco de perguntas e estudo da frente do par de apoio. O ensaio cruzado do domingo saiu do plano em 05/12 (M11) | Felipe | Pergunta do banco que o integrante não sabe responder |
| R8 | Kit e Aula 10 falam em equipes de até 3 → o grupo tem 4 → ajuste na avaliação | Negócio · Organizacional | 1 × 3 = 3 | Médio | Evitar: confirmar com o professor. Sem contato possível antes da defesa, o risco fica aceito (M10) | Felipe | Resposta do professor |
| R9 | Código concentrado e PRs mexendo no mesmo app.py → conflitos de merge → atraso | Projeto · Pessoas | 2 × 3 = 6 | Alto | Minimizar: um PR por vez em app.py, rebase depois de cada merge e revisão de cada PR | Felipe | PR aberto há mais de meio dia ou conflito de merge |
| R10 | Oito PRs esperando revisão ao mesmo tempo → merges e tag rc1 atrasam → pouco tempo para o teste de retomada | Projeto · Pessoas | 2 × 3 = 6 | Alto | Minimizar: pedir a revisão no GitHub e no chat do grupo, com o passo a passo de aprovação do GUIA_GIT.md, e juntar na ordem logo depois de cada aprovação | Felipe | PR sem aprovação no sábado, às 10h |

## Situação em 05/12/2026

- **R1:** o indicador disparou de 01/12 a 03/12: o feito ficou acima da linha ideal ([A09](A09-status-e-burndown.md)). Em 04/12, com os merges, voltou para baixo dela. Nenhum item Must foi cortado; o D08 ficou em parte (A10, M04).
- **R2:** Plano B pronto em 04/12: o slide de Plano B, no fim da apresentação, com 7 capturas da demonstração. O teste de retomada passou em 04/12 (M08). O vídeo de reserva, que era a segunda contingência, saiu do plano em 04/12 (A10, M09). Em 05/12, à noite, a ferramenta repetiu os cinco passos da demonstração no navegador, com os dados do dia, e todos passaram (M11).
- **R3:** em monitoramento, mas o indicador não pôde ser medido: o quadro foi preenchido de uma vez em 04/12, com a ferramenta de IA (M05), e não dia a dia, então não dá para saber se algum card ficou parado mais de um dia. A execução pela ferramenta (A10, M03 e M05) diminuiu a dependência de cada pessoa.
- **R4:** o indicador provavelmente disparou: não anotamos quem rodou os testes até qua 02, e o Gabriel só entrou no repositório em 03/12, às 08h24. A causa foi tratada no PR 0 (#23, 03/12): .python-version, versões fixadas e testes em banco de memória (D01, D02 e D07). Desde então, o pipeline roda os testes num ambiente limpo a cada PR.
- **R5:** indicador atingido (11 registros no A10), mas nenhum aumentou o escopo: dois reduzem o escopo (M04 e M09), e os outros mudam o processo.
- **R6:** mitigado: testes de caracterização no PR #28, escritos antes da refatoração e verdes antes e depois (L4).
- **R7:** a probabilidade subiu de 2 para 3 em 04/12. Quase todo o trabalho foi executado com a ferramenta de IA (A10, M03 e M05), então cada um precisa estudar a frente que defende. Em 05/12, o ensaio passou a ser individual (M11): cada um estuda sozinho a parte do par, e o indicador deixa de ser medido em grupo.
- **R8:** o professor aceitou a equipe de 4, mas não temos esse aceite por escrito, e não há como pedir antes da defesa. Em 05/12 apareceu outro ponto: no sorteio das apresentações de 10/11, só o Vitor ficou em 07/12; o Felipe, o Gabriel e o Matheus ficaram em 14/12. O risco fica aceito, com o plano da M10: os quatro apresentam juntos em 07/12 e, se o professor pedir para seguir o sorteio, cada um apresenta a própria parte na sua data.
- **R9:** sem conflito: os PRs #28 a #33 foram abertos em pilha, cada um sobre o anterior. O indicador de PR aberto há mais de meio dia disparou em 04/12 (R10). Os merges fora de ordem de 04/12 deixaram a documentação fora da pilha; ela voltou pelo PR #35, sem conflito.
- **R10:** o risco aconteceu em 04/12, antes da hora do indicador (sábado, às 10h): nenhum PR foi aprovado até a tarde, e os PRs #30 a #34 foram juntados sem aprovação nas branches da pilha (L1). Encerrado no mesmo dia com a M06: o Vitor juntou tudo na main no fim da tarde.
