# A07 · Registro de riscos

Cada risco tem um dono, que vigia e age, e um indicador, que é o sinal combinado de que o risco está acontecendo. A gente deu nota de 1 a 3 para a probabilidade e para o efeito; a multiplicação das duas dá a exposição, e 6 ou mais é alto (SOMMERVILLE, 2018).

O plano de 01/12 tinha dez riscos. Aqui ficaram os cinco que mais pesaram, com o número original.

| Risco | Nível | O que fazer | Dono | Indicador |
| --- | --- | --- | --- | --- |
| R1 · Prazo de seis dias | Alto (3 × 3) | Usar a reserva de horas; se atrasar, cortar escopo e não a data | Felipe | Horas restantes acima da linha ideal por um dia |
| R2 · Demonstração falhar no dia | Alto (2 × 3) | Sistema no notebook, demonstração testada antes e o mesmo roteiro rodando num teste a cada PR | Vitor | Teste de retomada falha |
| R4 · Máquinas diferentes no grupo | Alto (3 × 2) | Python 3.12 fixo e README testado do zero | Vitor | Alguém sem rodar os testes até 02/12 |
| R7 · Arguição individual | Alto (3 × 2) | Roteiro, banco de perguntas e estudo da parte do colega | Felipe | Pergunta do banco sem resposta |
| R10 · PRs esperando revisão | Alto (2 × 3) | Pedir revisão no GitHub e no chat e juntar na ordem | Felipe | PR sem aprovação no sábado de manhã |

Os outros cinco eram: alguém ficar indisponível, o escopo crescer, a refatoração quebrar o que funcionava, a equipe de 4 num Kit pensado para até 3, e conflito de merge.

O que aconteceu com os cinco da tabela:

- Prazo: o indicador disparou de 01 a 03/12, quando o feito ficou acima da linha ideal do [burndown](A09-status-e-burndown.md). Em 04/12 a construção entrou na main e a linha voltou para baixo. Nada obrigatório foi cortado.
- Demonstração: o teste de retomada passou em 04/12, e em 05/12, à noite, os passos da demonstração foram testados no navegador, com os dados do dia. Todos passaram. Na versão simples dos slides saiu o slide de Plano B que ficava depois do agradecimento, e em 06/12 o Plano B saiu também do roteiro da demonstração (M16). O que segura esse risco é o teste `test_roteiro_demo`, que roda os mesmos passos a cada PR.
- Máquinas diferentes: a causa foi tratada no PR #23, com a versão do Python e das bibliotecas fixadas e os testes num banco em memória. Desde então o pipeline roda tudo num ambiente limpo a cada PR.
- Arguição: a probabilidade subiu de 2 para 3 em 04/12. Como houve apoio de IA no código e nos documentos, o grupo precisava praticar como explicar as decisões por conta própria. Por isso cada um estuda a parte que defende e a do colega de apoio.
- PRs esperando revisão: aconteceu em 04/12. Nenhum PR foi aprovado até a tarde, e os PRs #30 a #34 foram juntados sem aprovação. No mesmo dia a gente passou a deixar só a conta do Vitor juntar os PRs, e isso virou a primeira das [lições aprendidas](A12-licoes-aprendidas.md).
