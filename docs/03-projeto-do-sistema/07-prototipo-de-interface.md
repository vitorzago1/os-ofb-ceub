# Protótipo de interface: as telas da Release 2.0

> **Estas telas não são um protótipo desenhado antes do código.** São capturas do sistema pronto, tiradas em 04/12/2026, depois dos PRs de código. A EAP (item 2.3) pedia UML, modelo de dados e protótipo prontos antes do primeiro PR de feature, e isso não aconteceu: o PR da F1 (#29) foi aberto às 08h05 e os diagramas, às 08h55. As telas mostram que o sistema atende F1, F2 e F3, mas não serviram para guiar a construção. É a lição [L5](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md): no próximo projeto, as telas começam como rascunho, antes do código.

As capturas foram feitas com o sistema rodando com os dados de demonstração (`flask --app app seed`). Os dados são criados em relação à data do dia, então no dia da apresentação as telas mostram o mesmo cenário: um contrato quase sem saldo, uma OS atrasada há 3 dias e ordens em vários status.

## Resumo: cada tela e o requisito que ela mostra

| Tela | Funcionalidade | Regra |
| --- | --- | --- |
| [Painel do gestor](#painel-do-gestor) | F3 | RN-05 |
| [Contratos: comprometido e saldo](#contratos-comprometido-e-saldo) | F1 | RN-01 |
| [Emissão bloqueada pelo saldo](#emissão-bloqueada-pelo-saldo) | F1 | RN-01 |
| [Lista de OS/OFB com o selo de atraso](#lista-de-osofb-com-o-selo-de-atraso) | F3 | RN-05 |
| [Filtro "Só atrasadas"](#filtro-só-atrasadas) | F3 | RN-05 |
| [Minhas pendências do fiscal técnico](#minhas-pendências-do-fiscal-técnico) | F2 | RN-04 |
| [Trilha da ordem](#trilha-da-ordem) | esteira e hora de Brasília | D11 |

## Painel do gestor

![Painel do gestor: 5 ordens, R$ 95.000,00 emitidos e 1 atrasada em destaque](telas/01-painel.jpg)

O cartão vermelho **Atrasadas** conta as ordens com prazo vencido e leva direto ao filtro "Só atrasadas" (F3, RN-05). Os valores aparecem em reais no padrão brasileiro (D12).

## Contratos: comprometido e saldo

![Lista de contratos com as colunas Comprometido e Saldo](telas/02-contratos-saldo.jpg)

O CT-002/2026 vale R$ 100.000,00 e já tem R$ 95.000,00 comprometidos em ordens; sobram R$ 5.000,00 de saldo (F1, RN-01).

## Emissão bloqueada pelo saldo

![Formulário de emissão recusando uma OS de R$ 6.000,00 com o aviso de saldo](telas/03-emissao-bloqueada.jpg)

Uma OS de R$ 6.000,00 no CT-002/2026 é recusada com o aviso "Valor excede o saldo de R$ 5.000,00." e nada é gravado (F1, RN-01). É o gateway "Valor dentro do saldo e prazo na vigência?" do [BPMN to-be](../02-processo-e-requisitos/01-processo-bpmn.md), e o caminho está no [diagrama de sequência](05-uml-sequencia.md). Na lista de escolha do contrato, o formulário mostra o saldo de cada um.

## Lista de OS/OFB com o selo de atraso

![Lista de OS/OFB: a OS-2026-001 tem o selo vermelho Atrasada há 3 dias](telas/04-lista-com-atraso.jpg)

A OS-2026-001 venceu há 3 dias e continua "Emitida", ou seja, a contratada ainda não entregou. Por isso ganha o selo **Atrasada há 3 dias** (F3, RN-05). As ordens já entregues não ganham selo, mesmo com o prazo vencido. Os status aparecem por extenso (D12).

## Filtro "Só atrasadas"

![Lista filtrada mostrando só a OS-2026-001](telas/05-filtro-so-atrasadas.jpg)

Com a caixa "Só atrasadas" marcada, a lista mostra apenas as ordens que o gestor precisa cobrar (F3).

## Minhas pendências do fiscal técnico

![Tela Minhas pendências do fiscal técnico com duas ordens e os botões da próxima etapa](telas/06-minhas-pendencias.jpg)

O fiscal técnico vê só as 2 ordens que esperam uma ação dele, da mais urgente para a menos urgente, com os botões da próxima etapa. O número ao lado de "Minhas pendências", no menu, é o total da tela (F2, RN-04). Cada papel vê a sua própria lista.

## Trilha da ordem

![Detalhe da OS-2026-004 com a trilha do processo, da etapa mais nova para a mais antiga](telas/07-trilha-da-ordem.jpg)

A trilha mostra cada etapa da OS/OFB, da mais nova para a mais antiga, com quem fez e a hora de Brasília (D11). As etapas dos dados de demonstração são gravadas no mesmo minuto, por isso todas mostram 08:11.
