# A09 · Status, burndown e valor agregado

Para acompanhar uma semana de trabalho, a gente mostrou o andamento dia a dia de dois jeitos. O burndown mostra quanto trabalho estimado faltava. O valor agregado compara o que estava previsto com o que já tinha sido entregue. A rubrica pede pelo menos um dos dois.

O ponto de partida foi o plano de 01/12, com as estimativas do grupo. As datas dos PRs ajudaram a organizar o status e o burndown. O valor agregado compara, em horas estimadas, o que já tinha sido entregue com o que estava previsto para aquele dia.

![Burndown da Release 2.0: horas restantes por dia, com a linha ideal, o trabalho já na main e o trabalho com PR aberto](burndown.svg)

O gráfico parte de 70,4 h, que são as horas das [estimativas](A05-estimativas.md) sem as atividades contínuas (status e reuniões). A linha ideal cai por igual até 06/12. Uma atividade conta como feita no dia em que entra na main por um PR com o pipeline verde. A linha de PR aberto mostra o que já estava pronto, mas ainda esperava o merge.

Em 01/12, o plano e o que já estava pronto começavam em 0,0 h, então o IDP ficou sem valor. Em 02/12, o plano previa 26,9 h acumuladas e o que tinha sido entregue ainda estava em 0,0 h. O IDP ficou em 0,00. Em 03/12, foram 5,5 h entregues de 42,0 h planejadas, com IDP de 0,13. Nos dois dias, o projeto estava atrasado.

Em 04/12, o total entregue chegou a 62,1 h para 53,8 h planejadas, com IDP de 1,15. Em 05/12, o planejado e o entregue ficaram em 62,1 h, com IDP de 1,00. O projeto estava no prazo nos dois dias. Em 06/12, o plano chegava a 70,4 h, e o total entregue e o IDP ficaram em branco.

VP é o valor planejado, que vem do plano de 01/12. VA é o valor agregado, ou seja, quantas horas estimadas correspondem ao que já ficou pronto. Os dois são acumulados. A gente divide VA por VP para obter o IDP. Quando o resultado fica abaixo de 1,00, o trabalho está atrás do plano.

De 01 a 03/12 a gente ficou atrás do plano, porque o PR #23 esperava revisão e só entrou na main em 03/12. Em 04/12 toda a construção entrou na main e o restante caiu para 8,3 h. O IDP passou de 1 porque coisas planejadas para 05/12 já estavam prontas. Em 05/12 o VA e o VP empatam e o projeto está no plano; os PRs desse dia só acertaram documentos que já contavam como feitos.

O grupo não anotou as horas reais, então o custo real e o IDC aparecem como "não medido" na aba A09 da [planilha do Kit](Kit_Artefatos_OS_OFB_2.0.xlsx). A linha de 06/12 fica sem VA porque ninguém vai anotar as horas do ensaio individual.

As 8,3 h que sobram no burndown são o ensaio individual, que ficou por conta de cada um, sem anotar as horas.
