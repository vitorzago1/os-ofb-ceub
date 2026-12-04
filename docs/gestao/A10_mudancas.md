# A10 · Registro de mudanças

Nenhuma mudança entra no plano sem passar por aqui (Sommerville, 2018, seção 25.3). Quem decide é o grupo, e o que muda o escopo combinado com o professor é avisado a ele.

| ID | Data | Solicitante | Mudança | Válida? | Impacto e custo | Decisão | Decidido por | Implementada e testada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M01 | 01/12 | Grupo, no plano | Limite de WIP de 2 itens em "Fazendo" por pessoa, e não 2 no quadro todo: o Kit pensa em equipes de até 3, e o grupo tem 4 | Sim | Sem custo; adapta a regra do Kit ao tamanho do grupo | Aprovada | Grupo | Sim, na regra do quadro |
| M02 | 03/12 | Grupo (pedido do Vitor) | Fluxo de Git no nível do grupo: sem proteção da main, marcos e rótulos opcionais, ruff e meta de 70% fora do pipeline, e o GUIA_GIT.md com o passo a passo | Sim | Menos passos para o grupo; os testes e a cobertura continuam em todo PR; cerca de 1 h de trabalho | Aprovada | Grupo | Em revisão: PR #24 |
| M03 | 03/12 | Grupo | As mudanças passam a ser executadas com a ferramenta de IA (Claude Code), pela conta do GitHub do Vitor, em vez de cada integrante commitar na própria conta | Sim | Todos os commits ficam na conta do Vitor; a evidência de cada um passa a ser a aprovação dos PRs e a defesa; o uso fica declarado no README | Aprovada | Grupo | Sim, desde 03/12 |
| M04 | 04/12 | Vitor (qualidade) | D08 em parte: a contratada deixa de acessar Contratos e Relatórios; o vínculo da contratada com o contrato fica para a 3.0, porque o sistema não liga usuário a contrato | Sim | Reduz o escopo da 2.0; a issue #8 continua aberta | Aprovada | Grupo, no PR #30 | Em revisão: PR #30 (test_d08_*) |
| M05 | 04/12 | Vitor | O Kit A01 a A12, as Fichas 1, 2, 9 e 10 e o burndown passam a ser redigidos com a ferramenta de IA, a partir do plano de 01/12. O Felipe continua apresentando e respondendo pela gestão | Sim | Sem custo de prazo; o Felipe precisa estudar os documentos antes do ensaio (R7) | Aprovada | Vitor | Em revisão: PR #34 |

Nenhuma das cinco aumentou o escopo: quatro mudam o processo de trabalho, e a M04 reduz o escopo da 2.0. O indicador do risco R5 (mais de duas solicitações) foi atingido, mas sem crescimento de escopo; ver o [A07](plano.md#a07-riscos).
