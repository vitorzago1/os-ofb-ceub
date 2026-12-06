# A10 · Registro de mudanças

Toda mudança no plano depois de 01/12 passa por este registro: o que mudou, o impacto e quem decidiu (SOMMERVILLE, 2018). Pela regra do plano, quem decide é o grupo, e o que mexe no escopo combinado é avisado ao professor. A última coluna diz quem decidiu e onde a mudança aparece no repositório.

| ID | Data | Mudança | Impacto | Decisão e PR |
| --- | --- | --- | --- | --- |
| M01 | 01/12 | Limite de 2 itens em Fazendo por pessoa, e não por coluna, porque o grupo tem 4. | Sem custo; a planilha confere o limite do Kit, que é mais rígido. | Grupo; o quadro cumpre os dois limites. |
| M02 | 03/12 | Fluxo de Git mais simples, sem o ruff no pipeline e com um guia passo a passo. | Menos passos; os testes continuam rodando em todo PR. | Grupo, a pedido do Vitor; PR #24. |
| M03 | 03/12 | O grupo pede que, daqui em diante, as mudanças feitas com apoio do Claude Code saiam pela conta do Vitor. O PR 0 e as issues já tinham saído por essa conta. | Os commits ficam na conta do Vitor, e o uso está declarado no README. | Grupo; vale desde 03/12. |
| M04 | 04/12 | O defeito do acesso da contratada fica em parte: ela perde Contratos e Relatórios, e o resto vai para a 3.0. | Reduz o escopo; a issue #8 continua aberta. | Vitor; PR #30. |
| M05 | 04/12 | O Kit, as Fichas 1, 2, 9 e 10 e o burndown são preparados com base no plano de 01/12. | Sem custo de prazo; o Felipe estuda os documentos para apresentar a gestão. | Vitor; PR #34, na main pelo #35. |
| M06 | 04/12 | Só a conta do Vitor junta PRs, na ordem e com o pipeline verde, sem aprovação de outro integrante. | Acaba o merge sem revisão, mas some a revisão de outra pessoa no GitHub. | Grupo; vale desde 04/12. |
| M07 | 04/12 | As Fichas 1 e 2 são fechadas só com o que o Vitor consegue comprovar. | As entregas do Ciclo 1 dos outros ficam fora da Ficha 1. | Vitor; PR #35. |
| M08 | 04/12 | O teste de retomada é feito em um clone novo, seguindo só o README. Outra equipe não participou. | A evidência é mais fraca que a pedida, e a v2.0.0 sai um dia antes. | Vitor; PR #36. |
| M09 | 04/12 | O vídeo de reserva da demonstração sai do plano, e a reserva vira o slide de Plano B. | Reduz o escopo e libera o Matheus no sábado. | Grupo; PR #38. |
| M10 | 05/12 | Sem contato com o professor, os quatro apresentam em 07/12; se ele pedir o sorteio de 10/11, o Vitor fica em 07/12 e os outros em 14/12. | Sem custo de prazo, porque os slides já são divididos por pessoa. | Vitor; PR #43. |
| M11 | 05/12 | O plano passa a prever ensaios individuais, verificação dos testes e da demonstração antes da defesa e envio no AVA pelo Vitor. | Ninguém mede o tempo total da fala em conjunto. | Vitor; PR #43. |
| M12 | 05/12 | A pedido do grupo, os textos, a planilha e os slides foram simplificados. Os slides ganharam paleta própria e ficaram com o material principal. | Sem custo de prazo; menos material para estudar. | Grupo; PR #44. |
| M13 | 06/12 | Revisão do grupo: o Gabriel deixou os textos mais informais, e o Felipe pediu para tirar dos slides a caixa sobre IA e os rodapés. A frase sobre o uso de IA passa a ser dita na apresentação, no slide 4. A parte 4 ganhou prints da instalação e dos testes. | Sem custo de prazo. | Grupo; PR #45. |
| M14 | 06/12 | A pedido do Gabriel: o caminho crítico passa a incluir o H, a frase das pendências no slide fala do papel de cada pessoa, os trechos sobre IA foram revisados com base nos registros, e os Word da entrega passam a ser os do Gabriel. | Sem custo de prazo. | Grupo, a pedido do Gabriel; PRs #46 e #47. |
| M15 | 06/12 | A pedido do Gabriel, os trechos sobre o uso de IA ficam mais neutros: os documentos dizem o que foi feito em cada etapa, e o uso do Claude fica declarado numa frase só, a mesma do slide 4. | Sem custo de prazo. | Grupo, a pedido do Gabriel; PR #48. |
| M16 | 06/12 | O Plano B sai do roteiro da demonstração: se o sistema não abrir, a gente não volta mais para as telas do slide 10. O que segura o risco é o teste `test_roteiro_demo`, que roda os mesmos passos a cada PR. | Sem custo de prazo. | Gabriel, no commit 8fda97c; o resto saiu no PR #50. |

Todas as dezesseis mudanças foram aprovadas. Nenhuma aumentou o escopo: a M04 e a M09 reduzem o escopo da 2.0, e as outras mudam o jeito de trabalhar. O sinal combinado para o risco de escopo crescer era ter mais de duas mudanças; ele disparou, mas sem escopo novo.

A M12 veio depois de o grupo ler a entrega e pedir uma versão mais simples: menos tabelas, texto menos formal, só o que a rubrica pede e slides com paleta própria (verde-petróleo e laranja, diferente da do professor). Com ela, o slide de Plano B da M09 saiu junto com os slides de apoio, e o Plano B da demonstração passou a ser voltar às telas do slide 10. Na M16, esse Plano B também saiu.

Depois da M11 a gente viu que a tarefa do AVA é individual. Então o envio não fica só com o Vitor: cada um manda o mesmo pacote pela própria conta.

Os riscos ligados a essas mudanças estão no [registro de riscos](A07-riscos.md), e as lições que vieram delas, nas [lições aprendidas](A12-licoes-aprendidas.md).
