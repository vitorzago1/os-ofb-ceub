# Slides da apresentação (versão em texto)

> Os 23 slides em PDF, um por página e sem as notas de fala, estão em [01-slides.pdf](01-slides.pdf). Se os slides mudarem, o PDF precisa ser gerado de novo.

Apresentação de 07/12/2026: 23 slides. Os slides 1 a 21 são apresentados em cerca de 15 minutos; os slides 22 (Referências) e 23 (Plano B) são de apoio para a arguição. Este arquivo traz o texto principal de cada slide, para ler no GitHub. As falas estão no [roteiro de apresentação](02-roteiro-de-apresentacao.md).

| Bloco | Slides | Quem apresenta |
| --- | --- | --- |
| O problema, a jornada e a gestão do projeto | 1 a 7 | Felipe |
| Processo, requisitos, projeto e rastreabilidade | 8 a 14 | Gabriel |
| Demonstração e arquitetura em camadas | 15 a 17 | Matheus |
| Testes, pipeline, issues e release | 18 e 19 | Vitor |
| Lições aprendidas e pedido de aceite | 20 e 21 | Felipe |
| Apoio: referências e Plano B | 22 e 23 | não apresentados |

---

## Slide 1 · Capa

**OS/OFB 2.0 · Saldo, prazos e pendências** (Felipe)

- Engenharia de Software · Projeto Integrador · CEUB.
- A evolução do sistema de fiscalização de Ordens de Serviço e de Fornecimento de Bens: três melhorias pequenas, testadas e entregues por pull request.
- Imagem: painel do OS/OFB 2.0 com 5 ordens, R$ 95.000,00 emitidos e 1 ordem atrasada em destaque.
- Felipe Moura · Gabriel Guimarães · Matheus Santiago · Vitor Zago.
- Prof. Uender Amaral · 07/12/2026.

## Slide 2 · O problema

**O que o sistema de sala deixava passar** (Felipe)

O OS/OFB controla contratos de TI de um órgão público. Cada ordem passa por 12 etapas e 6 papéis até ser paga, mas três pontos do processo ficavam sem controle.

| Onde | Problema | Melhoria |
| --- | --- | --- |
| 1 · Na emissão | **Acima do saldo:** dava para emitir uma OS maior que o saldo do contrato, com prazo no passado ou num contrato vencido. | F1 · Saldo e vigência |
| 2 · No prazo | **Prazo em silêncio:** o prazo de entrega existia, mas nenhuma tela avisava quando ele passava. A cobrança dependia de memória. | F3 · Alerta de atraso |
| 3 · Na fila | **Fila escondida:** para achar o que esperava por ele, cada fiscal olhava a lista inteira de ordens, status por status. | F2 · Minhas pendências |

## Slide 3 · A jornada (Ficha 1)

**Do Ciclo 1 à Release 2.0** (Felipe)

- Ciclo 1, aulas de 27/07 a 03/11: U1 Visão geral, U2 Processos, U3 Requisitos, U4 Projeto, U5 Implementação, U6 Teste, U7 Gestão.
- Em 03/11 o OS/OFB já rodava numa máquina do grupo, com o primeiro defeito achado e corrigido: o hash scrypt (D01).

Ciclo 2, Projeto Integrador, de 01/12 a 07/12:

| Dia | Data | Marco |
| --- | --- | --- |
| Ter | 01/12 | Proposta, repositório e 22 defeitos em issues |
| Qui | 03/12 | PR 0: ambiente, testes isolados e pipeline |
| Sex | 04/12 | F1, F2, F3 e defeitos, um PR por tarefa; retomada e tag v2.0.0 |
| Dom | 06/12 | Ensaio com o banco de perguntas |
| Seg | 07/12 | Defesa e pedido de aceite |

## Slide 4 · O plano (A01, A03 e A05)

**Objetivo, entregas e donos** (Felipe)

Objetivo do Termo de Abertura: publicar a v2.0.0 com F1, F2 e F3, os defeitos obrigatórios corrigidos e a suíte verde no pipeline, com pelo menos 70% de cobertura em `app.py` e `models.py`, até 06/12/2026.

| Pacote | Dono | Assunto | O que inclui |
| --- | --- | --- | --- |
| 1 | Felipe | Gestão | Plano A01–A12, quadro e burndown |
| 2 | Gabriel | Requisitos e projeto | BPMN, histórias, UML e matriz |
| 3 | Matheus | Evolução | F1, F2, F3 e regras em camadas |
| 4 | Vitor | Qualidade | Ambiente, pipeline e testes |
| 5 | Vitor | Sustentação | README, retomada, ADRs e release |
| 6 | Felipe | Defesa | Slides, ensaio e envio no AVA |

## Slide 5 · O cronograma (A04)

**Seis dias, um caminho crítico** (Felipe)

| Tarefa | Dias planejados | Tipo |
| --- | --- | --- |
| Repositório e 22 issues | Ter 01 | crítico |
| BPMN, UML e protótipo | Ter 01 a Qua 02 | folga de ½ dia |
| Plano A02–A08 e Fichas | Ter 01 a Qui 03 | folga de 1 dia |
| PR 0 e caracterização | Qua 02 | crítico |
| F1 Saldo e vigência | Qui 03 | crítico |
| F2 e F3 | Sex 04 | crítico |
| Release, retomada e vídeo | Sáb 05 | crítico |
| Slides, A11 e A12 | Sáb 05 | crítico |
| Ensaio | Dom 06 | crítico |

- **Abordagem híbrida** (Sommerville, 23.2): a data e os marcos são fixos e planejados; o trabalho de cada dia é puxado pelo quadro Kanban. Se atrasar, corta-se escopo, nunca a data.
- O slide mostra o plano de 01/12. O vídeo de reserva, que estava no sábado, saiu do plano em 04/12 (A10, M09).

## Slide 6 · Os riscos (A07)

**Cada risco tem dono e indicador** (Felipe)

| ID | Risco | P × E | Resposta | Dono | Indicador |
| --- | --- | --- | --- | --- | --- |
| R1 | Prazo de seis dias deixa a entrega incompleta | 3 × 3 = 9, alto | Reserva de horas e linha de corte: corta escopo, não a data | Felipe | Horas restantes acima da linha ideal |
| R2 | A demonstração falha no dia | 2 × 3 = 6, alto | Plano B com as telas da demo e dados do dia | Vitor | Teste de retomada falha |
| R4 | Máquinas diferentes: "funciona na minha" | 3 × 2 = 6, alto | Python 3.12 fixo e README testado do zero | Vitor | Alguém sem rodar os testes |
| R9 | PRs mexendo no mesmo `app.py` | 2 × 3 = 6, alto | Um PR por vez, cada um revisado | Felipe | PR aberto há mais de meio dia |
| R6 | Refatorar quebra o que funcionava | 2 × 2 = 4, médio | Testes de caracterização antes de refatorar | Vitor | Pipeline vermelho na main |

Exposição = probabilidade × efeito, de 1 a 3 cada; 6 ou mais é alto. Tipos e indicadores conforme Sommerville (Fig. 22.3 e 22.6).

## Slide 7 · O acompanhamento (A09 e A10)

**Quadro, burndown e mudanças** (Felipe)

- Quadro Kanban: A fazer → Fazendo → Em revisão → Feito.
- No máximo 2 itens em "Fazendo" por pessoa e uma reunião curta por dia: o que fiz, o que vou fazer, o que me trava.
- Mudanças registradas no A10:
  - WIP de 2 por pessoa, e não 2 no quadro todo.
  - Git simplificado e, depois, uma conta só no GitHub (M02 e M06).
  - D08 em parte: o vínculo da contratada com o contrato foi para a 3.0.

Gráfico do A09: horas restantes por dia contra a linha ideal, sobre um escopo de 70,4 h estimadas.

| Dia | Ideal (h) | Feito, na main (h) | Com PR aberto (h) |
| --- | --- | --- | --- |
| Início | 70,4 | 70,4 | 70,4 |
| 01/12 | 58,7 | 70,4 | 64,9 |
| 02/12 | 46,9 | 70,4 | 64,9 |
| 03/12 | 35,2 | 64,9 | 64,9 |
| 04/12 (hoje, no gráfico) | 23,5 | 8,3 | 8,3 |
| 05/12 | 11,7 | | |
| 06/12 | 0,0 | | |

Em 04/12, todos os PRs entraram na main e as duas linhas se encontram em 8,3 h.

## Slide 8 · O processo (BPMN)

**Uma checagem na emissão e um alarme no prazo** (Gabriel)

- Raias: Gestor do contrato, Contratada e Fiscais.
- Fluxo: início → Preparar OS/OFB → gateway **"Valor dentro do saldo e prazo na vigência?"** → sim: Emitir OS/OFB; não: ajustar (volta para Preparar) → Entregar objeto (contratada) → Receber e avaliar (fiscais) → Resto da esteira, igual à v1.0 → Paga.
- Evento de tempo **"Prazo vencido"** na borda de Entregar objeto → **Cobrar contratada e registrar ocorrência** (raia do gestor).
- Em rosa, o que a Release 2.0 acrescentou: o gateway, o evento de tempo e a tarefa de cobrança. A borda tracejada é um evento de tempo que não interrompe a entrega.

Versão completa: [processo em BPMN](../02-processo-e-requisitos/01-processo-bpmn.md).

## Slide 9 · Os requisitos (Ficha 7)

**Histórias com critério e prioridade** (Gabriel)

História da F1, com critério no formato Dado, Quando, Então:

- Como **gestor do contrato**, quero que o sistema bloqueie OS/OFB acima do saldo ou fora da vigência, para não comprometer mais do que o contrato permite.
- Dado um contrato de R$ 250.000 com R$ 200.000 já emitidos, quando o gestor emite uma OS de R$ 50.000,01, então nada é gravado e aparece "Valor excede o saldo de R$ 50.000,00".

| Prioridade (MoSCoW) | Itens | Situação |
| --- | --- | --- |
| Must · obrigatório | F1 Saldo e vigência; F2 Minhas pendências; F3 Alerta de atraso; defeitos D01 a D08 | entrou na 2.0 |
| Should · importante | Defeitos de tela: D11 a D16 e D18; rota `/health` | entrou na 2.0 |
| Could · desejável | Glosa com valor; cancelar OS/OFB | fica para a 2.1 |
| Won't · não agora | Fiscais por contrato; anexos, PDF e e-mail; segregação de funções (D21) | fica para a 3.0 |

## Slide 10 · Casos de uso (UML)

**Três casos de uso novos** (Gabriel)

- Sistema OS/OFB com os casos: Emitir OS/OFB, **Validar saldo e vigência**, **Consultar pendências** e **Acompanhar ordens atrasadas** (em rosa, os novos).
- "Emitir OS/OFB" inclui («include») "Validar saldo e vigência".
- Atores e ligações:

| Ator | Casos de uso |
| --- | --- |
| Gestor do contrato | Emitir OS/OFB; Consultar pendências; Acompanhar ordens atrasadas |
| Fiscais | Consultar pendências |
| Contratada | Consultar pendências |
| Administrador | Consultar pendências; Acompanhar ordens atrasadas |

- Os outros quatro casos de uso já existiam na v1.0.0 ("Gerenciar contratos" ganhou a RN-03).

Versão completa: [casos de uso](../03-projeto-do-sistema/03-uml-casos-de-uso.md).

## Slide 11 · A máquina de estados (UML)

**A esteira não mudou: 12 estados e 3 voltas** (Gabriel)

- Caminho principal: Emitida → Recebimento provisório → Avaliação de qualidade → Avaliação de aderência → Recebimento definitivo → Glosa/sanção → Faturamento → Nota fiscal → Regularidades → Liquidação → Paga.
- O 12º estado é Demanda de correção.
- As três voltas (em rosa):
  - **Não conformidade:** Avaliação de qualidade → Demanda de correção → (**Correção entregue**) → Recebimento provisório.
  - **Não aderente:** Avaliação de aderência → Demanda de correção → (**Correção entregue**) → Recebimento provisório.
  - **Pendência documental:** a ordem fica em Regularidades até a documentação chegar.
- Em Emitida: "F3 conta o atraso enquanto a ordem está aqui".
- Cada transição tem um papel dono no `TRANSITIONS`, e um teste confere a matriz papel × status.

Versão completa: [máquina de estados](../03-projeto-do-sistema/06-uml-maquina-de-estados.md).

## Slide 12 · O modelo de dados (ADR-003)

**Nenhuma tabela nova: saldo e atraso são calculados** (Gabriel)

| Tabela | Campos mostrados no slide |
| --- | --- |
| `contract` | number, total_value, start_date, end_date |
| `service_order` | contract_id, value, status, due_date |
| `workflow_event` | order_id, action, to_status, created_at |
| `audit_log` | actor_id, action, entity |
| `user` | username, role, password_hash |

- Relações: um contrato tem N ordens; uma ordem tem N eventos; um usuário aparece em N ordens e N eventos; a auditoria tem 0 ou 1 usuário por registro.
- Calculado na hora, nunca guardado:

| Valor | Como é calculado |
| --- | --- |
| Saldo | valor total do contrato − soma das ordens emitidas |
| Atrasada | ordem ainda emitida e hoje depois do prazo |
| Dias de atraso | hoje − prazo, no horário de Brasília |
| Pendência | o status tem uma ação para o papel |

- As 5 tabelas são as da v1.0. O esquema não mudou, então o mesmo banco serve às duas versões.

Versão completa: [modelo de dados](../03-projeto-do-sistema/02-modelo-de-dados.md).

## Slide 13 · As telas novas

**As três telas novas, funcionando** (Gabriel)

| Funcionalidade | Imagem | O que mostra |
| --- | --- | --- |
| F1 · Saldo e vigência | formulário de emissão recusando uma OS de R$ 6.000,00 com o aviso "Valor excede o saldo de R$ 5.000,00" | A emissão acima do saldo é recusada, com o motivo, e nada é gravado. |
| F2 · Minhas pendências | tela Minhas pendências do fiscal técnico com duas ordens e os botões da próxima etapa | Cada papel vê só o que espera por ele; o menu mostra o total. |
| F3 · Alerta de atraso | lista de OS/OFB em que a OS-2026-001 tem o selo vermelho "Atrasada há 3 dias" | A ordem vencida ganha o selo "Atrasada há N dias", e o painel conta as atrasadas. |

As sete capturas, com a explicação de cada uma: [telas da Release 2.0](../03-projeto-do-sistema/07-prototipo-de-interface.md).

## Slide 14 · A rastreabilidade (Ficha 3)

**Do requisito ao teste, sem pontas soltas** (Gabriel)

| Requisito | Código | Testes | Evidência |
| --- | --- | --- | --- |
| RN-01: o valor da nova OS não passa do saldo do contrato | `services.py`, `validar_emissao()` | 5 testes, `pytest -k rn01` | PR #29: só entrou na main com o pipeline verde |

- **5** regras de negócio, todas com teste.
- **15** defeitos tratados, cada um com teste ou evidência.
- **0** testes sem um requisito na matriz.

Matriz completa: [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md).

## Slide 15 · A demonstração

**Ao vivo, em cinco passos** (Matheus)

| Passo | O que acontece | Funcionalidade |
| --- | --- | --- |
| 1 | Contratos: o CT-002/2026 tem R$ 95.000,00 comprometidos e R$ 5.000,00 de saldo. | F1 |
| 2 | Nova OS de R$ 6.000,00 nesse contrato: bloqueada, "Valor excede o saldo". | F1 |
| 3 | Uma OS de R$ 1.000,00 com prazo depois do fim do contrato: bloqueada pela vigência. | F1 |
| 4 | Painel com "Atrasadas 1": o filtro mostra a OS-2026-001, atrasada há 3 dias. | F3 |
| 5 | Janela do fiscal técnico: em Minhas pendências, "Avaliação conforme" na OS-2026-002. O contador cai de 2 para 1. | F2 |

Este roteiro é o teste `test_roteiro_demo`: ele roda a cada pull request, com os mesmos dados. Detalhes em [demonstração](04-demonstracao.md).

## Slide 16 · A arquitetura (ADR-001 e ADR-002)

**As regras saíram das rotas** (Matheus)

| Camada | Módulos | Como é testada |
| --- | --- | --- |
| Apresentação | `app.py` (rotas, login e papéis), `templates/` (telas em Jinja2), `forms.py` (campos do formulário) | testes de integração, pelo navegador simulado |
| Regras de negócio (sem Flask, novidade da 2.0) | `workflow.py` (quem pode agir em cada status), `services.py` (saldo, vigência e atraso) | testes de unidade com data fixa: 100% de cobertura |
| Dados | `models.py` (tabelas em SQLAlchemy), SQLite (o banco é um arquivo) | os mesmos testes, com banco em memória |

Versão completa: [arquitetura](../03-projeto-do-sistema/01-arquitetura.md).

## Slide 17 · As decisões (Ficha 6)

**Três decisões registradas em ADR** (Matheus)

| ADR | Decisão | Descartado | Consequência |
| --- | --- | --- | --- |
| ADR-001 · aceita | Monólito Flask + SQLite em camadas | Django, PostgreSQL ou API separada: reescreveriam o sistema no meio do ciclo | Sobe com um comando e o banco é um arquivo. É a decisão mais difícil de reverter. |
| ADR-002 · aceita | Regras numa camada sem Flask | Deixar nas rotas, onde a regra já estava repetida, ou nos modelos | As regras são testadas sem navegador, com 100% de cobertura. |
| ADR-003 · aceita | Saldo e atraso calculados na hora | Coluna de saldo, soma no próprio SQL ou rotina diária | O saldo nunca fica desatualizado, e a soma em Decimal não perde centavos. |

Os três ADRs: [pasta de ADRs](../07-sustentacao-e-encerramento/02-adrs/).

## Slide 18 · A qualidade

**Pipeline verde a cada pull request** (Vitor)

- **95** testes automatizados, todos passando.
- **93%** de cobertura, contando linhas e ramos.
- **3.12**: a mesma versão do Python nas máquinas e no pipeline.

Cobertura por arquivo (a meta do plano é 70%):

| Arquivo | Cobertura |
| --- | --- |
| `app.py` | 90% |
| `models.py` | 100% |
| `services.py` | 100% |
| `workflow.py` | 100% |

## Slide 19 · A entrega (Sommerville, cap. 25)

**Do defeito à release, tudo rastreado** (Vitor)

| Passo | Exemplo | O que aconteceu |
| --- | --- | --- |
| 1 · Mudança | Issue #1 | D01, severidade alta: o hash scrypt falhava no macOS. Achado em 03/11. |
| 2 · Versão | PR #23 | Python 3.12 fixo, testes isolados e pipeline. Aprovado após o merge (L1). |
| 3 · Construção | Pipeline verde | Instala do zero e roda os 95 testes. |
| 4 · Release | v2.0.0 | Tag e notas de versão publicadas no GitHub. |

- **22** defeitos registrados como issues, com rótulo de severidade.
- **15** tratados na 2.0; os outros seguem abertos para a 2.1 e a 3.0.
- **1** pull request por tarefa; na `main`, só com o pipeline verde.

Detalhes em [documentação da release](../07-sustentacao-e-encerramento/01-documentacao-da-release.md).

## Slide 20 · As lições aprendidas (A12)

**Três erros que viraram regra** (Felipe)

| Lição | O que aconteceu | Ação |
| --- | --- | --- |
| L1 · 03/12 e 04/12 · Merge sem aprovação | No PR 0, o revisor clicou em Merge achando que aprovava. Em 04/12, cinco PRs foram juntados sem aprovação e fora de ordem. | Uma conta só, a do Vitor, junta os PRs, de baixo para cima e com o pipeline verde (M06). |
| L2 · 04/12 · PRs #28 a #30 · Estilo travando o pipeline | Três pull requests ficaram vermelhos só por formatação, com todos os testes passando. | Formatamos o código, e o PR #24 tira a formatação do pipeline. Os testes e a cobertura continuam em todo PR. |
| L3 · 04/12 · PR #32 · Trilha fora de ordem | Nas capturas da demo, etapas gravadas no mesmo instante apareciam trocadas na trilha da ordem. | Desempate pela ordem de gravação e um teste novo, para o erro não voltar. |

As cinco lições (L1 a L5): [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md).

## Slide 21 · O encerramento (A11)

**Pedimos o aceite da Release 2.0** (Felipe)

- Prazo cumprido: v2.0.0 publicada antes do ensaio.
- Critérios de aceitação de F1, F2 e F3 atendidos e testados.
- Pipeline verde na main: 95 testes e 93% de cobertura.
- Retomada: o sistema sobe do zero só com o README, em 14 s.
- Obrigado! Perguntas?

Situação do aceite: [aceite, pendências e lições](../07-sustentacao-e-encerramento/04-aceite-pendencias-e-licoes.md).

## Slide 22 · Referências (apoio, não é apresentado)

- BRASIL. Lei nº 14.133, de 1º de abril de 2021. Lei de Licitações e Contratos Administrativos.
- BRASIL. Ministério da Economia. Secretaria de Governo Digital. Instrução Normativa SGD/ME nº 94, de 23 de dezembro de 2022.
- DENNIS, Alan; WIXOM, Barbara Haley; ROTH, Roberta M. Análise e projeto de sistemas. 5. ed., 2014.
- FEATHERS, Michael C. Working effectively with legacy code, 2004.
- HUMBLE, Jez; FARLEY, David. Continuous delivery, 2010.
- NYGARD, Michael. Documenting architecture decisions, 2011.
- OBJECT MANAGEMENT GROUP. Business Process Model and Notation (BPMN): version 2.0, 2011.
- POLO, Rodrigo Cantú. Validação e teste de software, 2020.
- PRESSMAN, Roger S.; MAXIM, Bruce R. Engenharia de software: uma abordagem profissional. 9. ed., 2021.
- PROJECT MANAGEMENT INSTITUTE. A guide to the project management body of knowledge (PMBOK guide). 8. ed., 2025.
- SOMMERVILLE, Ian. Engenharia de software. 10. ed., 2018.
- VARGAS, Ricardo Viana. Gerenciamento de projetos: estabelecendo diferenciais competitivos. 9. ed., 2018.
- VAZQUEZ, Carlos Eduardo; SIMÕES, Guilherme Siqueira. Engenharia de requisitos: software orientado ao negócio, 2016.

As referências completas, no formato ABNT, e onde cada uma é usada: [referências](06-referencias.md).

## Slide 23 · Plano B, se a demo falhar (apoio)

**A demonstração em sete telas** (Matheus, só se a demonstração ao vivo falhar)

| Passo do slide 15 | Tela |
| --- | --- |
| 1 | Saldo de R$ 5.000,00: lista de contratos, o CT-002/2026 tem R$ 95.000,00 comprometidos e R$ 5.000,00 de saldo |
| 2 | OS de R$ 6.000,00 recusada: formulário de emissão com o aviso "Valor excede o saldo de R$ 5.000,00" |
| 4 | Painel: 1 atrasada (cartão vermelho Atrasadas mostrando 1) |
| 4 | Atrasada há 3 dias: lista de OS/OFB com o selo vermelho na OS-2026-001 |
| 4 | Filtro "Só atrasadas": lista mostrando apenas a OS-2026-001 |
| 5 | Pendências do fiscal: Minhas pendências do fiscal técnico com duas ordens e os botões da próxima etapa |
| 5 | Trilha da ordem: detalhe da OS-2026-004 com a trilha do processo, da etapa mais nova para a mais antiga |

Como usar: o número é o passo do slide 15. O passo 3, da vigência, não tem tela: o aviso é igual ao da tela 2, com o motivo do prazo.
