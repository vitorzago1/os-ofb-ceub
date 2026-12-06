# Slides da apresentação (versão em texto)

> Os 27 slides em PDF, um por página e sem as notas de fala, estão em [01-slides.pdf](01-slides.pdf). O arquivo editável (PowerPoint) fica com o grupo, fora do repositório. Se os slides mudarem, o PDF precisa ser gerado de novo.

Apresentação de 07/12/2026: 27 slides. Os slides 1 a 24 são apresentados em cerca de 17 minutos e meio (17 min 35 s somando os tempos do roteiro); os slides 25 a 27 são de apoio para a arguição. Este arquivo traz o texto principal de cada slide, para ler no GitHub. As falas estão no [roteiro de apresentação](02-roteiro-de-apresentacao.md).

| Bloco | Slides | Quem apresenta |
| --- | --- | --- |
| O problema, o objetivo, a jornada e a gestão do projeto | 1 a 8 | Felipe |
| Processo em BPMN, requisitos, casos de uso, dados e rastreabilidade | 9 a 14 | Gabriel |
| As telas, a demonstração ao vivo, a arquitetura e os ADRs | 15 a 18 | Matheus |
| Testes, versionamento, release, sustentação e o que fica para depois | 19 a 22 | Vitor |
| Lições aprendidas e pedido de aceite | 23 e 24 | Felipe |
| Apoio: referências, máquina de estados e Plano B | 25 a 27 | só se precisar |

---

## Slide 1 · Capa

**OS/OFB 2.0 · Saldo, prazos e pendências** (Felipe)

- Nome do projeto, integrantes, professor e data.
- As três melhorias: F1 saldo e vigência, F2 Minhas pendências e F3 alerta de atraso.
- Link do repositório: https://github.com/vitorzago1/os-ofb-ceub.

## Slide 2 · O problema

**Três pontos sem controle no OS/OFB** (Felipe)

O OS/OFB controla contratos de TI de um órgão público. Cada ordem passa por 12 etapas e 6 papéis até ser paga, e três pontos ficavam sem controle.

- O OS/OFB controla contratos de TI; cada ordem passa por 12 etapas e 6 papéis.
- Na emissão: ordem acima do saldo, com prazo no passado ou em contrato vencido (D03) → F1.
- No prazo: nenhuma tela avisava o atraso → F3.
- Na fila: cada fiscal procurava suas ordens na lista inteira → F2.

## Slide 3 · Objetivo e escopo (A01)

**O que a versão 2.0 se propôs a fazer** (Felipe)

O objetivo e o escopo estão no Termo de Abertura. O que ficou de fora foi decidido no começo, para caber em seis dias.

- Objetivo SMART do A01: v2.0.0 até 06/12 com F1, F2, F3, D01 a D08, suíte verde e 70% de cobertura em app.py e models.py.
- Entra: F1, F2, F3, defeitos obrigatórios, defeitos de tela e /health.
- Fica de fora: glosa com valor, cancelamento, fiscais por contrato, anexos, PDF, e-mail, segregação de funções (D21) e nuvem.

## Slide 4 · A jornada (Ficha 1)

**Do Ciclo 1 à versão 2.0** (Felipe)

- Ciclo 1: etapas U1 a U7 nas aulas de 27/07 a 03/11; em 03/11 o sistema rodava e apareceu o D01.
- Ciclo 2: 01/12 proposta, repositório e issues; 03/12 PR 0; 04/12 F1–F3, retomada e v2.0.0; 05/12 revisão final; 06/12 ensaio; 07/12 defesa.
- Decisões: três melhorias pequenas (Ficha 7), caracterização antes (PR #28), regras sem Flask (ADR-002), conta única para os merges (M06).

## Slide 5 · EAP e estimativa (A03 e A05)

**Quem cuidou de cada parte e quanto tempo levaria** (Felipe)

A EAP divide o trabalho em seis pacotes, cada um com um dono. A estimativa foi feita por PERT, tarefa por tarefa.

- Seis pacotes da EAP com dono: Gestão e Defesa (Felipe), Requisitos e projeto (Gabriel), Evolução (Matheus), Qualidade e Sustentação (Vitor).
- PERT: 79,6 h estimadas para 110 h de capacidade; reserva de 38%.

## Slide 6 · Cronograma (A04)

**O plano de seis dias e o que aconteceu** (Felipe)

- Gráfico de barras do plano de 01/12 (A04), com o caminho crítico em rosa e as tarefas com folga em cinza.
- Coluna Real: PR 0 em 03/12 (um dia depois); F1–F3, rc1, retomada e v2.0.0 em 04/12; vídeo cancelado (M09); ensaio e envio a fazer.
- Abordagem híbrida (Sommerville, 23.2): marcos fixos e Kanban; corta-se escopo, não a data.

## Slide 7 · Riscos (A07)

**Riscos com dono e indicador** (Felipe)

Exposição = probabilidade × efeito, de 1 a 3 cada (6 ou mais é alto). O indicador é o sinal de que o risco está acontecendo.

- Tabela com R1, R2, R4, R6 e R10: risco, exposição, dono, indicador e situação em 05/12.
- R1 (prazo, exposição 9) e R10 (PRs sem aprovação) aconteceram; o R4 provavelmente também, com a causa tratada no PR 0; o R6 foi mitigado com a caracterização.

## Slide 8 · Burndown e mudanças (A09 e A10)

**Como acompanhamos o andamento** (Felipe)

- Burndown do A09: linha ideal, trabalho na main e trabalho com PR aberto, de 01/12 a 05/12 (parcial, às 19h30).
- Acima da linha ideal até 03/12 (R1); em 04/12 caiu para 8,3 h; em 05/12, IDP 1,00, faltando o ensaio e o envio no AVA.
- Mudanças do A10: M02 e M06 (Git mais simples e conta única), M04 (D08 em parte), M08 (retomada pela ferramenta de IA), M09 (sem vídeo de reserva).

## Slide 9 · Processo em BPMN, parte 1

**O processo de fiscalização: da emissão à aderência** (Gabriel)

- BPMN 2.0, parte 1: pool com quatro raias (gestor, contratada, fiscal técnico ou requisitante, fiscal administrativo).
- Em rosa, o que a 2.0 acrescentou: tarefa Preparar OS/OFB e gateway 'Cabe no saldo e na vigência?' (F1); evento de tempo de borda não interruptivo 'Prazo vencido' → Cobrar a contratada → Ocorrência registrada (F3).
- Fluxo: emitir → entregar → receber provisório → avaliar qualidade (volta para corrigir) → avaliar aderência (volta para corrigir) → link A.

## Slide 10 · Processo em BPMN, parte 2

**Do recebimento definitivo ao pagamento** (Gabriel)

- BPMN 2.0, parte 2, igual nas duas versões: receber definitivo → verificar glosa/sanção (também pelo fiscal administrativo) → autorizar faturamento → registrar nota fiscal → conferir regularidades → 'Documentos em dia?' (laço de pendência documental) → registrar pagamento → Ordem paga.
- A F2 não aparece porque é uma tela, não uma atividade.

## Slide 11 · Requisitos e prioridade (Ficha 7)

**Histórias com critério de aceitação e MoSCoW** (Gabriel)

- História da F1 (issue #25) com critério Dado/Quando/Então: OS de R$ 50.000,01 com R$ 50.000 de saldo não é gravada.
- MoSCoW (Ficha 7): Must F1–F3 e D01–D08 (D08 em parte); Should defeitos de tela e /health (D09, D10, D22 para a 2.1); Could glosa, cancelamento, D17, D19, D20 (2.1); Won't fiscais por contrato, anexos, PDF, e-mail, D21 (3.0).

## Slide 12 · Casos de uso (UML)

**Três casos de uso novos, um para cada melhoria** (Gabriel)

- Diagrama de casos de uso com os atores (gestor, fiscais, contratada, administrador) e oito casos.
- Novos em rosa: Validar saldo e vigência («include» em Emitir OS/OFB, F1), Consultar pendências (F2), Acompanhar ordens atrasadas (F3).

## Slide 13 · Modelo de dados (ADR-003)

**Nenhuma tabela nova: saldo e atraso são calculados** (Gabriel)

- Cinco tabelas da v1.0 (contract, service_order, workflow_event, user, audit_log) e as relações 1:N.
- Nenhuma tabela ou coluna nova: saldo, atraso, dias de atraso e pendência são calculados na hora (ADR-003).

## Slide 14 · Rastreabilidade (Ficha 3)

**Do requisito ao teste, com exemplo** (Gabriel)

A matriz liga cada regra ao código que a implementa, aos testes que a conferem e ao PR em que entrou.

- Exemplo da matriz: RN-01 → services.py validar_emissao() → 5 testes (pytest -k rn01) → PR #29.
- 5 regras com teste e 15 defeitos tratados (D08 em parte); só a segregação de funções (D21) segue sem teste, para a 3.0.

## Slide 15 · As telas novas

**As três melhorias na tela** (Matheus)

- Capturas das telas novas: emissão bloqueada pelo saldo (F1), Minhas pendências (F2) e lista com o selo de atraso (F3).

## Slide 16 · Demonstração ao vivo

**O sistema funcionando, em cinco passos** (Matheus)

- Cinco passos ao vivo: saldo do CT-002 (F1), emissão de R$ 6.000 bloqueada (F1), prazo fora da vigência bloqueado (F1), painel e filtro de atrasadas (F3), Minhas pendências do fiscal técnico (F2).
- O roteiro é o teste test_roteiro_demo, que roda a cada PR.

## Slide 17 · Arquitetura (ADR-001 e ADR-002)

**As regras de negócio saíram das rotas** (Matheus)

O sistema continua um monólito Flask com SQLite, em três camadas. A novidade da 2.0 é a camada do meio.

- Três camadas: apresentação (app.py, templates, forms.py), regras de negócio (workflow.py e services.py, sem Flask, novidade da 2.0) e dados (models.py e SQLite).
- Regras testadas com data fixa; testes de caracterização antes da refatoração (PR #28).

## Slide 18 · Decisões de arquitetura (ADRs e Ficha 6)

**Três decisões registradas em ADR** (Matheus)

Cada ADR tem o contexto, a decisão, a alternativa descartada e as consequências.

- ADR-001: monólito Flask + SQLite em camadas (descartados Django, PostgreSQL, API separada).
- ADR-002: regras numa camada sem Flask (descartado deixar nas rotas ou nos modelos).
- ADR-003: saldo e atraso calculados na hora, soma em Decimal (descartados coluna de saldo, soma no SQL, rotina diária); exceção anotada para os totais do painel e dos relatórios.

## Slide 19 · Qualidade e testes

**Testes rodando a cada pull request** (Vitor)

- 95 testes, todos passando; 93% de cobertura (linha e ramo); Python 3.12 nas máquinas e no pipeline.
- Cobertura: app.py 90%, forms.py 96%, models.py, services.py e workflow.py 100%; meta do plano 70%.
- Execuções: pipeline na main no merge do PR #42 (05/12, 00h56) e execução local na revisão de 05/12.

## Slide 20 · Versionamento e release

**Do defeito à versão publicada** (Vitor)

Um exemplo do caminho completo no GitHub. Os números do quadro de baixo valem para o projeto todo.

- Caminho de exemplo: issue #1 (https://github.com/vitorzago1/os-ofb-ceub/issues/1) → PR #23 (https://github.com/vitorzago1/os-ofb-ceub/pull/23) → GitHub Actions (https://github.com/vitorzago1/os-ofb-ceub/actions) → release v2.0.0 (https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0).
- 22 defeitos como issues, 15 tratados na 2.0, 17 PRs até 05/12.

## Slide 21 · Sustentação (Fichas 4 e 8)

**O que deixamos para quem assumir o sistema** (Vitor)

- Para quem assumir: README, CHANGELOG e notas de versão, três ADRs e roteiro de retomada.
- Retomada testada em 04/12 num clone novo, só com o README: 14 s; feita pela ferramenta de IA, não por outra equipe (M08).
- Falta o aceite do professor (A11).

## Slide 22 · Entregue e próximos passos

**O que foi entregue e o que fica para depois** (Vitor)

- Entregue na v2.0.0 (04/12): F1–F3, 15 defeitos, 95 testes e pipeline, documentação, Kit e Fichas.
- 2.1: D09, D10, D22, D17, D19, D20, glosa com valor, cancelamento e totais do painel em Decimal.
- 3.0: contratada ligada aos contratos (resto do D08), fiscais por contrato, segregação de funções (D21), anexos, PDF e e-mail.

## Slide 23 · Lições aprendidas (A12)

**O que aprendemos** (Felipe)

Cada lição tem a data, o fato, a causa e uma ação para o próximo projeto.

- L1: merge sem aprovação (03 e 04/12) → conta única com pipeline verde (M06).
- L2: estilo travando o pipeline → formatar antes; pipeline só com testes (PR #24).
- L4 (repetir): caracterizar antes de refatorar.
- L5 (evitar): diagramas feitos depois do código.

## Slide 24 · Encerramento e pedido de aceite (A11)

**Pedimos o aceite da versão 2.0** (Felipe)

- Critérios de sucesso do A01 com evidência: prazo, critérios de aceitação, pipeline verde e retomada (pela ferramenta, M08).
- Pedido de aceite (A11), agradecimento e link do repositório.

## Slide 25 · Referências

**Referências** (apoio)

- Referências da apresentação, em ABNT, e o link do repositório.

## Slide 26 · Máquina de estados (UML)

**A esteira não mudou: 12 estados e 3 voltas** (apoio)

- Máquina de estados igual à da v1.0: 12 estados, de Emitida a Paga, e três voltas (não conformidade, não aderência, pendência documental).

## Slide 27 · Plano B da demonstração

**A demonstração em sete telas** (Matheus)

- Sete capturas da demonstração, numeradas pelos passos do slide 16, para usar se a demo ao vivo falhar.
