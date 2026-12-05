# Plano do projeto (A02 a A08)

Linha de base de 01/12/2026. Em 04/12 entrou a situação de cada risco; as mudanças estão no [A10](A10_mudancas.md).

## A02 Partes interessadas

Poder e interesse vão de 1 (baixo) a 3 (alto). A estratégia segue a regra do Kit: poder e interesse altos, gerenciar de perto; só poder, manter satisfeito; só interesse, manter informado; nenhum dos dois, monitorar.

| Parte interessada | Papel | Poder | Interesse | Estratégia | Necessidade de informação |
| --- | --- | --- | --- | --- | --- |
| Professor Uender Amaral | Patrocinador e avaliador | 3 | 3 | Gerenciar de perto | Status por iteração, riscos altos, mudanças de escopo e pedido de aceite (A11) |
| Gestor do contrato (papel no sistema) | Emite OS/OFB e responde pelo saldo | 3 | 3 | Gerenciar de perto | Saldo e vigência na emissão (F1) e ordens atrasadas (F3) |
| Fiscais técnico, requisitante e administrativo (papéis no sistema) | Usuários principais da esteira | 2 | 3 | Gerenciar de perto | O que depende de cada um (F2) e mudanças de tela |
| Contratada (papel no sistema) | Executa e entrega a ordem | 1 | 2 | Manter informado | O que deixa de ver (D08 em parte) e os prazos das ordens |
| Colega de outra equipe | Faz o teste de retomada | 1 | 2 | Manter informado | README e roteiro de retomada (docs/retomada.md) |
| Turma B | Assiste à defesa | 1 | 1 | Monitorar | Apresentação de 07/12 |

Os papéis do sistema (gestor, fiscais e contratada) representam os usuários de um contrato público de TI (IN SGD/ME 94/2022). No PI, quem fala por eles é o professor, dono do estudo de caso.

## A03 Estrutura Analítica do Projeto

Decomposta por entregas, pela regra dos 100%: todo o trabalho do grupo está aqui, e só ele.

| Código | Pacote ou entrega | Descrição | Critério de aceitação | Responsável |
| --- | --- | --- | --- | --- |
| **1** | **Gestão** | Gerenciamento do projeto | Plano em docs/gestao e quadro atualizado | Felipe |
| 1.1 | TAP e plano | A01 a A08 preenchidos no Kit | Revisado pelo grupo até qua 02 | Felipe |
| 1.2 | Status e mudanças | A09 com burndown e A10 | Atualizados a cada dia | Felipe |
| 1.3 | Encerramento | A11, A12 e Ficha 10 | Aceite e lições registrados até sáb 05 | Felipe |
| **2** | **Requisitos e projeto** | Modelos que guiam a evolução | Artefatos em docs/diagramas, ligados às regras RN | Gabriel |
| 2.1 | BPMN | Processo antes e depois da 2.0 | Depois, com o gateway de saldo e o evento de prazo | Gabriel |
| 2.2 | Histórias e MoSCoW | Histórias de F1, F2 e F3 e backlog priorizado (Ficha 7) | Uma issue por história, com critérios Dado/Quando/Então | Gabriel |
| 2.3 | UML, dados e protótipo | Casos de uso, classes, sequência, estados, modelo de dados e telas | Coerentes com F1, F2 e F3 e prontos antes do primeiro PR de feature | Gabriel |
| 2.4 | Rastreabilidade | Ficha 3: regra → código → teste → PR | Toda RN ligada a código e teste | Gabriel |
| **3** | **Evolução** | Funcionalidades da 2.0 | F1, F2 e F3 na main por PR revisado | Matheus |
| 3.1 | Regras em camadas | workflow.py e services.py, com testes de caracterização | Testes de caracterização verdes antes e depois | Matheus |
| 3.2 | F1 Saldo e vigência | RN-01 a RN-03 na emissão de OS/OFB | Critérios de RN-01 a RN-03 passando | Matheus |
| 3.3 | F2 Minhas pendências | RN-04: a fila de cada papel | Teste por papel passando | Matheus |
| 3.4 | F3 Alerta de atraso | RN-05: selo, contador e filtro | Teste com data fixa passando | Matheus |
| 3.5 | Defeitos Must | D01 a D08 | Cada issue fechada por PR com teste | Matheus, com o Vitor |
| **4** | **Qualidade** | Ambiente, testes e pipeline | Pipeline verde na main | Vitor |
| 4.1 | Ambiente reproduzível | Python 3.12, versões fixadas e .env | Sistema sobe do zero com o README | Vitor |
| 4.2 | Pipeline de testes | GitHub Actions | Roda a cada push e PR | Vitor |
| 4.3 | Suíte e cobertura | pytest e pytest-cov | 70% ou mais em app.py e models.py | Vitor |
| 4.4 | Issues de defeitos | D01 a D22 no GitHub | 22 issues com rótulos de severidade, prioridade e módulo | Vitor |
| **5** | **Sustentação** | Handover para outra equipe | Outra pessoa sobe e entende o sistema sem ajuda | Vitor |
| 5.1 | README e retomada | README.md e docs/retomada.md | Seguidos à risca no teste de retomada | Vitor |
| 5.2 | ADRs | ADR-001 a ADR-003 (Ficha 6) | Cada ADR com a alternativa descartada | Matheus |
| 5.3 | Release | Tags v2.0.0-rc1 e v2.0.0, com notas | Tag e notas de versão publicadas | Vitor |
| 5.4 | Teste de retomada | Colega de outra equipe, numa máquina limpa | Resultado registrado no A11 | Gabriel |
| **6** | **Defesa** | Apresentação de 07/12 | 15 minutos, ensaiada | Felipe |
| 6.1 | Slides e roteiro | Slides com notas e colas | Tempos por pessoa fechando 15 minutos | Felipe |
| 6.2 | Ensaio | Banco de perguntas da arguição | Cada um responde às perguntas do banco | Todos |
| 6.3 | Envio no AVA | Entrega final | Enviado até dom 06 | Felipe |

## A04 Cronograma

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

## A05 Estimativas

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

## A06 Responsabilidades

| Integrante | Papel | Responde por | Fichas | Par de apoio |
| --- | --- | --- | --- | --- |
| Felipe | Gerente do projeto | Kit A01 a A12, quadro, cronograma, riscos, status e burndown, slides de abertura e fechamento | 1, 2, 9 e 10 | Gabriel |
| Gabriel | Processo, requisitos e projeto | BPMN, histórias e MoSCoW, rastreabilidade, UML, modelo de dados, protótipo e teste de retomada | 3, 5 e 7 | Felipe |
| Matheus | Desenvolvimento da evolução | F1, F2 e F3, camada de serviço, correção dos defeitos, ADRs e demonstração | 6 | Vitor |
| Vitor | Qualidade, ambiente e release | Ambiente reproduzível, pipeline, testes e cobertura, issues, release e roteiro de retomada | 4 e 8 | Matheus |

Matriz RACI: R executa, A responde (um único A por linha), C é consultado, I é informado.

| Entrega | Felipe | Gabriel | Matheus | Vitor | Professor |
| --- | --- | --- | --- | --- | --- |
| Plano do projeto (A01 a A12) | A/R | C | C | C | I |
| Quadro Kanban e status diário | A/R | R | R | R | I |
| BPMN, histórias e backlog | C | A/R | C | I | I |
| UML, modelo de dados e protótipo | I | A/R | C | I | I |
| F1, F2 e F3 | I | C | A/R | C | I |
| ADRs | I | C | A/R | C | I |
| Ambiente, pipeline e testes | I | I | R | A/R | I |
| Issues de defeitos e correções | I | I | R | A/R | I |
| Release v2.0.0 e roteiro de retomada | C | R | C | A/R | I |
| Fichas 1 a 10 | A/R | R | R | R | I |
| Apresentação e ensaio | A/R | R | R | R | I |
| Aceite final (A11) | R | I | I | I | A |

Com 4 pessoas são 12 vias de comunicação, pela fórmula n × (n − 1) (Sommerville, 2018, p. 627). Por isso o grupo usa um quadro só e uma reunião curta por dia. Desde 03/12, a execução no GitHub é feita com a ferramenta de IA, pela conta do Vitor ([A10](A10_mudancas.md), M03 e M05). A RACI continua valendo para quem responde por cada entrega na defesa.

## A07 Riscos

Exposição = probabilidade × efeito, de 1 a 3 cada; 6 ou mais é alto. Classes (projeto, produto, negócio) e tipos seguem Sommerville (2018, p. 610 e Fig. 22.3); estratégias e indicadores, as Fig. 22.5 e 22.6.

| ID | Risco: causa → evento → efeito | Classe · tipo | P × E | Nível | Estratégia e ação | Dono | Indicador |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Seis dias de prazo → tarefas atrasam → entrega incompleta no domingo | Projeto · Estimativa | 3 × 3 = 9 | Alto | Minimizar: Reserva de horas do A05 e linha de corte: se atrasar, corta-se escopo, não a data (Sommerville, 23.4) | Felipe | Horas restantes no A09 acima da linha ideal por um dia |
| R2 | Demonstração falha no dia → apresentação sem sistema → perde a nota da defesa | Projeto · Tecnologia | 2 × 3 = 6 | Alto | Contingência: Plano B no último slide, com 7 capturas da demonstração, sistema no notebook da apresentação e dados de demonstração gerados a partir do dia | Vitor | Teste de retomada falha |
| R3 | Integrante indisponível → frente parada → gargalo | Projeto · Pessoas | 2 × 3 = 6 | Alto | Minimizar: Pares de apoio (Felipe e Gabriel, Matheus e Vitor) e tudo no repositório | Felipe | Card parado mais de um dia em "Fazendo" |
| R4 | Máquinas diferentes (Windows, macOS, Python 3.9) → "funciona na minha máquina" → horas perdidas | Projeto · Ferramentas | 3 × 2 = 6 | Alto | Evitar: Python 3.12 fixo, tzdata no Windows e README testado do zero | Vitor | Alguém sem rodar os testes até o fim de qua 02 |
| R5 | Pedidos de "só mais uma tela" → escopo cresce → atraso | Projeto · Requisitos | 2 × 2 = 4 | Médio | Evitar: Toda mudança passa pelo A10 e só entra trocando por outro item | Felipe | Mais de duas solicitações no A10 |
| R6 | Refatorar o app.py → quebra o que funcionava → retrabalho | Produto · Tecnologia | 2 × 2 = 4 | Médio | Minimizar: Testes de caracterização antes de refatorar; PR só entra com o pipeline verde | Vitor | Pipeline vermelho na main |
| R7 | Arguição individual → alguém não domina a frente que não fez → perde nota | Negócio · Pessoas | 3 × 2 = 6 | Alto | Minimizar: Colas no roteiro, banco de perguntas e ensaio cruzado no domingo, cada um explicando a frente de outro | Felipe | Pergunta sem resposta no ensaio |
| R8 | Kit e Aula 10 falam em equipes de até 3 → o grupo tem 4 → ajuste na avaliação | Negócio · Organizacional | 1 × 3 = 3 | Médio | Evitar: Confirmar com o professor | Felipe | Resposta do professor |
| R9 | Código concentrado e PRs mexendo no mesmo app.py → conflitos de merge → atraso | Projeto · Pessoas | 2 × 3 = 6 | Alto | Minimizar: Um PR por vez em app.py, rebase depois de cada merge e revisão de cada PR | Felipe | PR aberto há mais de meio dia ou conflito de merge |
| R10 | Oito PRs esperando revisão ao mesmo tempo → merges e tag rc1 atrasam → pouco tempo para o teste de retomada | Projeto · Pessoas | 2 × 3 = 6 | Alto | Minimizar: Pedir a revisão no GitHub e no chat do grupo, com o passo a passo de aprovação do GUIA_GIT.md, e juntar na ordem logo depois de cada aprovação | Felipe | PR sem aprovação no sábado, às 10h |

**Situação em 04/12/2026, à noite:**

- **R1:** Indicador disparou de 01/12 a 03/12: o feito ficou acima da linha ideal (A09). Em 04/12, com os merges, voltou para baixo dela. Nenhum item Must foi cortado; o D08 ficou em parte (A10, M04).
- **R2:** Plano B pronto em 04/12: slide 23 com 7 capturas da demonstração. O teste de retomada passou em 04/12 (M08). O vídeo de reserva, que era a segunda contingência, saiu do plano em 04/12 (A10, M09).
- **R3:** Em monitoramento. A execução pela ferramenta de IA (A10, M03 e M05) reduziu a dependência de cada pessoa.
- **R4:** Mitigado no PR 0 (#23, 03/12): .python-version, versões fixadas e testes em banco de memória (D01, D02 e D07).
- **R5:** Indicador atingido (9 registros no A10), mas nenhum aumentou o escopo: duas reduzem o escopo (M04 e M09), e as outras mudam o processo.
- **R6:** Mitigado: testes de caracterização no PR #28, antes da refatoração, verdes antes e depois (L4).
- **R7:** Probabilidade subiu de 2 para 3 em 04/12: quase todo o trabalho foi executado com a ferramenta de IA (A10, M03 e M05), então cada um precisa estudar a frente que defende.
- **R8:** Encerrado: o professor aceitou a equipe de 4.
- **R9:** Sem conflito: os PRs #28 a #33 foram abertos em pilha, cada um sobre o anterior. O indicador de PR aberto há mais de meio dia disparou em 04/12 (R10). Os merges fora de ordem de 04/12 deixaram a documentação fora da pilha; ela voltou pelo PR #35, sem conflito.
- **R10:** Disparou em 04/12: nenhum PR aprovado até a tarde, e os PRs #30 a #34 foram juntados sem aprovação nas branches da pilha (L1). Encerrado no mesmo dia com a M06: o Vitor juntou tudo na main no fim da tarde.

## A08 Comunicação

| Informação | Público | Frequência | Canal | Responsável |
| --- | --- | --- | --- | --- |
| Status do projeto (A09) | Professor e grupo | A cada iteração | docs/gestao no GitHub | Felipe |
| Riscos altos | Grupo | Imediata | Chat do grupo | Dono do risco |
| Reunião curta da equipe | Grupo | Diária, 15 min | Presencial ou chamada | Felipe |
| Aviso de PR juntado na main | Grupo | A cada merge | Chat do grupo, com o link do PR | Vitor |
| Mudanças de escopo (A10) | Grupo e professor | Quando houver | docs/gestao e chat do grupo | Felipe |
| Notas de versão | Professor e avaliadores | A cada release (rc1 e 2.0.0) | GitHub Releases e CHANGELOG.md | Vitor |
| Roteiro e colas da apresentação | Grupo | Até dom 06 | Doc compartilhado do roteiro | Felipe |
| Entrega final | Professor | Até 07/12, 23:59 | AVA | Felipe |
