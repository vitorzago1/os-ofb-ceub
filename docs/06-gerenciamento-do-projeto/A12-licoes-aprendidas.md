# A12 · Lições aprendidas

O que repetir, o que evitar e o que mudar. Cada lição foi registrada no dia em que aconteceu, com o fato, a causa e a ação (Sommerville, 2018, seção 23.2.2).

| Área de foco | O que aconteceu | Causa | Repetir ou evitar | Ação para o próximo projeto |
| --- | --- | --- | --- | --- |
| Monitoramento e controle | L1 · 03/12 · PR #23: o revisor clicou em Merge achando que estava aprovando; a aprovação ficou registrada 11 minutos depois do merge. Repetiu em 04/12: os PRs #30 a #34 foram juntados sem aprovação, nas branches da pilha e fora de ordem | main sem proteção (a regra exige GitHub Pro num repositório privado), a tela de revisão desconhecida do grupo e, em 04/12, o GUIA_GIT.md ainda fora da main | Evitar: merge sem "approved" e fora de ordem | Uma pessoa só junta, de baixo para cima na pilha, com o pipeline verde. Em 04/12 o grupo passou a usar só a conta do Vitor (A10, M06) |
| Execução | L2 · 04/12 · PRs #28 a #30: três PRs ficaram vermelhos só por formatação, com todos os testes passando | Checagem de estilo (ruff) no pipeline, e o PR #24, que a tirava, ainda fora da main | Evitar: travar o pipeline por estilo | Formatar antes do push; o pipeline fica com os testes e a cobertura (PR #24) |
| Execução | L3 · 04/12 · PR #32: a trilha da ordem mostrava fora de ordem as etapas gravadas no mesmo instante | A trilha ordenava só pela hora, e o seed grava várias etapas no mesmo segundo | Evitar: ordenar só por data e hora | Desempate pelo id, que segue a ordem de gravação, e um teste novo em tests/test_defeitos.py |
| Planejamento | L4 · 04/12 · PR #28: as regras saíram do app.py sem quebrar a esteira | Os testes de caracterização foram escritos antes de mexer e ficaram verdes antes e depois | Repetir: caracterizar antes de refatorar | Começar toda refatoração pelos testes de caracterização (Feathers, 2004) |
| Planejamento | L5 · 04/12 · PR #33: os diagramas (UML, modelo de dados e telas) foram desenhados depois dos PRs de código; a EAP 2.3 pedia antes do primeiro PR de feature | O projeto existia só como texto na proposta (regras RN-01 a RN-05 e histórias), e a pressa de construir passou o código na frente dos modelos | Evitar: desenhar o projeto depois do código | Os diagramas entram num PR antes do primeiro PR de feature, e as telas começam como rascunho (protótipo), não como captura do sistema pronto |

## Detalhes

**L1 · Merge antes da aprovação (03/12, PR #23).** O revisor clicou em *Merge pull request* às 09:35 achando que estava aprovando; a aprovação foi enviada às 09:46. Nada mudou no código: o pipeline da `main` passou e as issues #1, #2 e #7 fecharam. O prejuízo foi na evidência, porque a aprovação aparece depois do merge, o contrário da definição de pronto. A proteção da `main`, que travaria o merge, exige GitHub Pro num repositório privado; por isso a regra virou um combinado do grupo.

**L1 de novo (04/12, PRs #30 a #34).** O pedido de revisão saiu às 15h35. Entre 15h38 e 15h40, os PRs #34, #32, #33, #31 e #30 foram juntados sem aprovação, cada um na branch do PR de baixo na pilha, e não na `main`. Nada mudou no código, mas a ordem fez diferença: o #32 entrou antes do #33, então a documentação (#33 e #34) ficou fora da corrente que chegava à `main` e voltou por um PR novo (#35). A repetição mostra que o combinado sozinho não bastou; uma causa provável é que o passo a passo de aprovação estava no GUIA_GIT.md, que só chegaria à `main` com o PR #24. Ação: o grupo passou a usar só a conta do GitHub do Vitor ([A10](A10-registro-de-mudancas.md), M06). Uma pessoa só junta, de baixo para cima na pilha, e nada entra na `main` sem o pipeline verde.

**L2 · Estilo travando o pipeline (04/12, PRs #28 a #30).** Por volta das 08h, três PRs ficaram vermelhos no passo de formatação (ruff), com todos os testes passando. Custou cerca de 30 minutos e um commit só de estilo, sem efeito no comportamento.

**L3 · Trilha fora de ordem (04/12, PR #32).** Nas capturas para a apresentação, a trilha de uma ordem trocava etapas gravadas no mesmo segundo. Nenhum dado estava errado, mas a trilha é a evidência de auditoria do processo e confundiria quem lê.

**L4 · Caracterizar antes de refatorar (04/12, PR #28).** Tirar as regras do `app.py` era o maior risco técnico (R6). Os testes de caracterização foram escritos antes de mexer e passaram antes e depois da refatoração: a esteira de fiscalização continuou igual.

**L5 · Diagramas depois do código (04/12, PR #33).** A EAP 2.3 pedia UML, modelo de dados e protótipo prontos antes do primeiro PR de feature. O F1 (#29) foi aberto às 08h05 e os diagramas, às 08h55. Eles conferem com o código, mas serviram para documentar, não para guiar a construção, que é o papel do projeto (Sommerville, 2018, cap. 5). As telas são capturas do sistema pronto, não um protótipo.
