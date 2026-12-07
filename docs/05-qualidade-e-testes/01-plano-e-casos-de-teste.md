# Plano e casos de teste

## O que a gente quis testar

A ideia foi conferir as três novidades da 2.0 (saldo e vigência, minhas pendências e alerta de atraso), a esteira de fiscalização que já existia e os defeitos corrigidos. As regras vieram do grupo. Cada regra virou um caso de teste.

Ficaram de fora: teste num navegador de verdade (os testes leem o HTML que o Flask devolve), teste de carga e a separação de funções, que ainda não existe no sistema. A meta era ter pelo menos 70% de cobertura no `app.py` e no `models.py`.

## Níveis de teste

- Unidade: uma regra sozinha, sem banco, com uma data fixa como "hoje".
- Integração: a rota inteira, com login, formulário, banco e a tela de resposta.
- Sistema: o roteiro da apresentação, passo a passo, com os dados de demonstração (`test_roteiro_demo`).
- Regressão. Antes de mexer no código, os testes de caracterização registraram como a esteira já funcionava. Se a mudança quebrasse alguma coisa, eles ficariam vermelhos.

## Técnicas

- Valores-limite: valor igual ao saldo e um centavo acima; prazo hoje e ontem; prazo no último dia do contrato e no dia seguinte.
- Partição de equivalência: valores inválidos (infinito, NaN, 3 casas, zero, negativo) contra o menor valor válido, R$ 0,01.
- Tabela de decisão: os 6 papéis contra os 12 status, para ver quem pode fazer o quê em cada um.
- Teste de defeito: cada defeito corrigido ganhou um teste que falhava antes da correção.

## Casos de exemplo

1. Valor igual ao saldo: contrato com R$ 50.000,00 de saldo e ordem de R$ 50.000,00. A ordem é emitida.
2. Um centavo acima: mesmo contrato, ordem de R$ 50.000,01. A emissão é bloqueada com o aviso "Valor excede o saldo de R$ 50.000,00."
3. Fim da vigência: contrato até 31/12/2026. Com prazo em 31/12/2026 a emissão passa; com prazo em 01/01/2027 ela é bloqueada.
4. Contrato vencido: vigência até 31/12/2025. O contrato não recebe ordem nova.
5. Reduzir o contrato: com R$ 200.000,00 comprometidos, o novo total de R$ 199.999,99 é bloqueado e o de R$ 200.000,00 passa.
6. Minhas pendências: com uma ordem em cada status, cada um dos 6 papéis vê só as ordens em que tem uma ação.
7. Atraso: ordem emitida com prazo ontem conta como atrasada há 1 dia; com prazo hoje, ainda não.
8. Papel sem permissão: a contratada tenta fazer o recebimento provisório. Aparece "Etapa inválida" e a ordem não muda.
9. Fórmula no CSV: a descrição "=1+1" sai no CSV como '=1+1 e não vira fórmula no Excel.

Todos esses casos estão nos testes automatizados e passaram. Para rodar um deles, use `pytest -k` com um pedaço do nome do teste, por exemplo `pytest -k test_rn02_prazo_igual_ao_fim`.

No caso do saldo, aparecer o aviso na tela é só uma parte da verificação. O teste também confere se a ordem recusada ficou fora do banco. Isso importa porque a emissão só estaria realmente bloqueada se o contrato continuasse com o mesmo comprometimento.
