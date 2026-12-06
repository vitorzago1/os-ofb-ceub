# Ficha 7 · Escopo da evolução no Ciclo 2

Responsável: Gabriel. Preenchida em 04/12/2026.

O incremento é a Release 2.0, "Saldo, prazos e pendências", priorizado com MoSCoW (M obrigatório, S importante, C desejável, W fora desta entrega). O backlog completo, com o motivo de cada defeito adiado, está no [backlog MoSCoW](../02-processo-e-requisitos/04-backlog-moscow.md).

| Mudança ou evolução | Prioridade | Critério de aceitação | Teste ou evidência |
| --- | :---: | --- | --- |
| F1 · Saldo e vigência na emissão | M | com R$ 50.000,00 de saldo, uma OS de R$ 50.000,01 não é gravada; prazo fora da vigência também bloqueia | `test_rn01_*` a `test_rn03_*`, PR #29 |
| F2 · Minhas pendências | M | cada papel vê só as ordens em que tem ação; o menu mostra o total; ordem paga nunca aparece | `test_rn04_*`, PR #30 |
| F3 · Alerta de atraso | M | prazo ontem mostra "Atrasada há 1 dia"; prazo hoje ainda não; ordem já entregue não conta | `test_rn05_*`, PR #31 |
| Os oito defeitos obrigatórios (um deles em parte) | M | cada defeito tem um teste que falhava antes e passa depois | PRs #23, #29 e #30 |
| Defeitos de tela e rota `/health` | S | telas no padrão brasileiro, CSV em colunas, telas de erro próprias | PRs #29 a #33 |
| Glosa com valor e cancelamento | C | não entra: mexe no meio da esteira | fica para a 2.1 |
| Fiscais por contrato, anexos, PDF, e-mail e segregação de funções | W | fora desta entrega: grande demais para seis dias | fica para a 3.0 |

- Recorte da Iteração 1 (01 a 03/12): repositório com a `v1.0.0`, os 22 defeitos como issues, o PR 0 com ambiente, testes isolados e pipeline (#23) e o fluxo de Git simplificado (#24). Depois vieram a construção (04/12, PRs #28 a #32 e tag `v2.0.0-rc1`) e a entrega (teste de retomada e tag `v2.0.0`, também em 04/12).
- Funcionalidades explicitamente fora do escopo: glosa com valor, cancelamento de OS/OFB, fiscais por contrato, anexos, termos em PDF, e-mail, segregação de funções e publicação na nuvem.
- Risco técnico principal: quebrar a esteira, que já funcionava, ao tirar as regras do `app.py`. A defesa foi escrever os testes de caracterização antes, no mesmo PR (#28).
- Definição de pronto: entrou na `main` por PR com o pipeline verde, os testes da mudança estão na matriz, a suíte antiga continua verde e a documentação foi atualizada no mesmo PR.
