# A12 · Lições aprendidas

O que a gente repetiria, o que evitaria e o que faria diferente no próximo projeto. Cada lição saiu de uma coisa que aconteceu de verdade no repositório, com o PR onde dá para ver.

1. Merge sem aprovação. Em 03/12 o PR #23 entrou na main pela conta do Matheus antes da aprovação (quem revisava clicou em Merge achando que estava aprovando), e em 04/12 os PRs #30 a #34 foram juntados pela conta do Gabriel sem aprovação e fora de ordem, nas branches da pilha.
   Da próxima vez: proteger a main desde o primeiro dia e deixar uma pessoa só juntar os PRs, na ordem e com o pipeline verde, que foi o que a gente fez a partir de 04/12.

2. Estilo travando o pipeline. Em 04/12 três PRs (#28 a #30) ficaram vermelhos só por formatação, e os testes nem chegaram a rodar, o que custou cerca de meia hora.
   Da próxima vez: formatar o código antes do push e deixar o pipeline só com os testes e a cobertura, como ficou no PR #24.

3. Trilha fora de ordem. A trilha de uma ordem trocava de lugar as etapas gravadas no mesmo segundo, o que confundiria quem lê a auditoria (PR #32).
   Da próxima vez: não ordenar só por data e hora; desempatar pelo id e cobrir o caso com um teste.

4. Testar antes de refatorar. As regras saíram do app.py sem quebrar nada porque os testes de caracterização vieram antes e ficaram verdes antes e depois da mudança (PR #28; FEATHERS, 2004).
   Da próxima vez: repetir, começando toda refatoração por esses testes.

5. Diagramas depois do código. O PR de F1 (#29) foi aberto antes do PR dos diagramas (#33), então UML, modelo de dados e telas serviram para documentar, e não para guiar a construção.
   Da próxima vez: diagramas e protótipo num PR antes do primeiro PR de código, com as telas começando como rascunho.

Sobre a primeira lição: a proteção da main, que travaria o merge, pedia GitHub Pro enquanto o repositório era privado. Ele ficou público em 04/12, à noite, e a main continua sem proteção, como o grupo decidiu no fluxo de Git simplificado (ver o [registro de mudanças](A10-registro-de-mudancas.md)).

Essas cinco lições também estão na aba A12 da [planilha do Kit](Kit_Artefatos_OS_OFB_2.0.xlsx).
