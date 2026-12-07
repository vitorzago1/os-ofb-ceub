# Protótipo de interface

As telas abaixo mostram capturas do sistema pronto, tiradas em 04/12 com os dados de demonstração (`flask --app app seed`). O plano era ter o protótipo antes do primeiro PR de funcionalidade, mas a construção passou na frente, e isso virou uma das [lições aprendidas](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md). Os dados são criados a partir da data do dia, então no dia da apresentação as telas mostram o mesmo cenário.

![Painel do gestor: 5 ordens, R$ 95.000,00 emitidos e 1 atrasada em destaque](telas/01-painel.jpg)

Painel do gestor: o cartão vermelho "Atrasadas" conta as ordens com prazo vencido e leva direto ao filtro (F3).

![Lista de contratos com as colunas Comprometido e Saldo](telas/02-contratos-saldo.jpg)

Contratos: o CT-002/2026 vale R$ 100.000,00, já tem R$ 95.000,00 comprometidos e sobram R$ 5.000,00 de saldo (F1).

![Formulário de emissão recusando uma OS de R$ 6.000,00 com o aviso de saldo](telas/03-emissao-bloqueada.jpg)

Emissão bloqueada: uma OS de R$ 6.000,00 no CT-002/2026 é recusada com "Valor excede o saldo de R$ 5.000,00." e nada é gravado (F1).

![Lista de OS/OFB: a OS-2026-001 tem o selo vermelho Atrasada há 3 dias](telas/04-lista-com-atraso.jpg)

Lista de OS/OFB: a OS-2026-001 venceu há 3 dias e continua "Emitida", por isso ganha o selo "Atrasada há 3 dias" (F3).

![Lista filtrada mostrando só a OS-2026-001](telas/05-filtro-so-atrasadas.jpg)

Filtro "Só atrasadas": a lista mostra só as ordens que o gestor precisa cobrar (F3).

![Tela Minhas pendências do fiscal técnico com duas ordens e os botões da próxima etapa](telas/06-minhas-pendencias.jpg)

Minhas pendências: o fiscal técnico vê só as 2 ordens que esperam uma ação dele, com o total no menu (F2).

![Detalhe da OS-2026-004 com a trilha do processo, da etapa mais nova para a mais antiga](telas/07-trilha-da-ordem.jpg)

Trilha da ordem: cada etapa da OS/OFB, da mais nova para a mais antiga, com quem fez e a hora de Brasília.

## Protótipo de referência da versão 2.0

O esboço usa o cenário da demonstração. Ele liga cada história à tela onde a pessoa toma uma decisão ou vê o resultado.

![Esboço com as telas Emitir OS/OFB, Minhas pendências e Atrasadas, usando o cenário da demonstração](telas/08-esboco-de-referencia.png)

Esboço feito após a implementação para as histórias F1, F2 e F3.

No formulário, a emissão também é bloqueada quando o prazo cai fora da vigência. Na lista de atrasadas, só entram ordens que seguem no status Emitida e já passaram do prazo. Os critérios completos ficam nas [histórias de usuário](../02-processo-e-requisitos/03-historias-de-usuario.md).
