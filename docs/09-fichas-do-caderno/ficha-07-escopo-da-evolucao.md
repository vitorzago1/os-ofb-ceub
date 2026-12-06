# Ficha 7 · Escopo da evolução no Ciclo 2

**Ficha 7 de 10** · Tema: escopo da evolução · Responsável: Gabriel · Situação em 04/12/2026

*Um incremento pequeno, testável e sustentável vale mais do que uma promessa ampla.*

O incremento escolhido é a Release 2.0, "Saldo, prazos e pendências". A prioridade segue o MoSCoW: M = obrigatório, S = importante, C = desejável, W = fora desta entrega.

| # | Mudança ou evolução | Prioridade | Critério de aceitação | Teste ou evidência |
| --- | --- | :---: | --- | --- |
| 1 | F1 · Saldo e vigência na emissão (RN-01, RN-02, RN-03) | M | Dado o contrato com R$ 200.000 emitidos de R$ 250.000, quando o gestor emite R$ 50.000,01, então nada é gravado e aparece "Valor excede o saldo de R$ 50.000,00". Prazo fora da vigência também bloqueia. | `test_rn01_*`, `test_rn02_*`, `test_rn03_*` (PR #29) |
| 2 | F2 · Minhas pendências (RN-04) | M | Cada papel vê só as ordens em que tem uma ação; o menu mostra o total. Ordem paga nunca aparece. | `test_rn04_*`, parametrizado pelos 6 papéis (PR #30) |
| 3 | F3 · Alerta de atraso (RN-05) | M | OS emitida com prazo ontem aparece como "Atrasada há 1 dia"; com prazo hoje, ainda não; já entregue, não conta. Painel com contador e filtro "Só atrasadas". | `test_rn05_*` (PR #31) |
| 4 | Defeitos Must: D01 a D08 (o D08 em parte) | M | Cada defeito de comportamento tem um teste que falhava antes e passa depois; os de ambiente são provados pelo pipeline. | `test_d04_*` a `test_d08_*`, testes de `test_ambiente.py` (D01 e D02), testes da F1 (D03), pipeline (PRs #23, #29 e #30) |
| 5 | Defeitos Should de tela (D11 a D16, D18) e rota `/health` | S | Telas no padrão brasileiro, CSV que abre em colunas, telas de erro próprias, verificação de saúde. | D11, D12, D14, D16 e D18 com testes `test_d11_*` a `test_d18_*` e a rota com `test_health_*` (PRs #31 e #32); D13 com `test_d13_*` (PR #29); D15 sem teste automático, conferido na revisão (PR #33) |
| 6 | Glosa com valor e cancelamento de OS/OFB | C | Não entra na 2.0: mexe no meio da esteira e precisaria devolver saldo ao contrato. | fica para a 2.1 |
| 7 | Fiscais designados por contrato, anexos, termos em PDF, e-mail e segregação de funções (D21) | W | Fora desta entrega: grandes demais para seis dias. | fica para a 3.0 |

Também ficaram para a 2.1 os defeitos D09, D10 e D22 (S) e D17, D19 e D20 (C), e para a 3.0 o resto do D08. O motivo de cada um está no [backlog MoSCoW](../02-processo-e-requisitos/04-backlog-moscow.md).

**Recorte da Iteração 1:** It1 · Planejamento (01 a 03/12): repositório com a linha de base `v1.0.0`, os 22 defeitos registrados como issues, PR 0 com ambiente reproduzível, testes isolados e pipeline (#23), e o fluxo de Git simplificado para o grupo (#24).

Para comparar, as iterações seguintes:

- It2 · Construção (04/12): testes de caracterização e camadas (#28), F1 (#29), F2 (#30), F3 (#31) e defeitos de tela (#32). Fecha com a tag `v2.0.0-rc1`.
- It3 · Entrega (05/12): documentação, teste de retomada, vídeo de reserva da demonstração e a tag `v2.0.0`. A retomada e a tag saíram em 04/12; o vídeo saiu do plano ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M09).

**Funcionalidades explicitamente fora do escopo:** glosa com valor e valor líquido a pagar, cancelamento de OS/OFB, fiscais designados por contrato, anexos de evidência, termos de recebimento em PDF, notificações por e-mail, segregação de funções (D21) e publicação na nuvem.

**Risco técnico principal:** quebrar a esteira de fiscalização, que já funcionava, ao tirar as regras do `app.py`. A defesa foi escrever os testes de caracterização antes de mexer, no mesmo PR (#28), e manter um PR por vez mexendo no `app.py`.

**Definição de pronto da evolução:** o código entrou na `main` por um PR com o pipeline verde (até 04/12, também com a aprovação de outro integrante; ver [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M06); os testes da mudança passam no pipeline e entram na matriz de rastreabilidade, de preferência com o código da regra ou do defeito no nome; a suíte que já existia continua verde; a documentação (README e matriz de rastreabilidade) foi atualizada no mesmo PR.

Referência: SOMMERVILLE (2018), cap. 4 — gestão e priorização de requisitos; cap. 9 — evolução de software.
