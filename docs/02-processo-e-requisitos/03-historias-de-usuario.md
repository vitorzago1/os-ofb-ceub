# Histórias de usuário

Para cada melhoria da 2.0, a gente escreveu uma história no formato "como [papel], quero [ação], para [benefício]". Os critérios em Dado, Quando, Então mostram o que o sistema precisa fazer para a história estar pronta. As histórias são as issues #25, #26 e #27, e os exemplos usam os mesmos valores dos testes.

## F1 · Saldo e vigência na emissão de OS/OFB (#25)

Como gestor do contrato, quero que o sistema bloqueie OS/OFB acima do saldo ou fora da vigência, para não comprometer mais do que o contrato permite.

Regras:

- Saldo: o valor da nova ordem não pode passar do saldo. Saldo é o valor total do contrato menos a soma das OS/OFB já emitidas nele.
- Vigência: o prazo tem que ficar entre hoje (ou o início da vigência, se for depois) e o fim da vigência. Contrato vencido não recebe ordem nova.
- Edição do contrato: o valor total não pode ficar abaixo do que já foi comprometido, e a vigência não pode terminar antes do maior prazo já emitido.

Critérios de aceitação:

1. Dado um contrato de R$ 250.000 com R$ 200.000 emitidos, quando o gestor emite uma OS de R$ 50.000, então ela é gravada e o saldo vai a R$ 0,00.
2. Dado o mesmo contrato, quando a OS é de R$ 50.000,01, então nada é gravado e aparece "Valor excede o saldo de R$ 50.000,00".
3. Dado um contrato válido até 31/12/2026, quando o prazo é 01/01/2027, então a emissão é bloqueada.
4. Dado um contrato com R$ 200.000 comprometidos, quando o gestor muda o valor total para R$ 199.999,99, então nada é gravado.

Na tela, a lista de contratos ganhou as colunas Comprometido e Saldo, e o formulário de emissão mostra o saldo de cada contrato. Os testes estão em `tests/test_f1_saldo_vigencia.py`.

## F2 · Minhas pendências (#26)

Como fiscal técnico, quero ver numa tela só as ordens que esperam uma ação minha, para não deixar nenhuma parada.

Regra: uma ordem é pendência de um papel quando o status atual tem pelo menos uma ação permitida a esse papel (tabela `TRANSITIONS` do `workflow.py`). Ordem paga nunca é pendência. A pendência é do papel, não da pessoa, porque o sistema ainda não liga usuário a contrato.

Critérios de aceitação:

1. Dada uma ordem em "recebimento provisório", quando o fiscal técnico abre Minhas pendências, então ela aparece. Para a contratada, não aparece.
2. Dada uma ordem "emitida", quando a contratada abre a tela, então ela aparece com a ação "Objeto entregue".
3. O menu mostra "Minhas pendências (N)", com N igual ao total da tela.
4. A lista vem ordenada pelo prazo, com as atrasadas primeiro. Para o admin, a tela se chama "Todas em aberto".

Os testes estão em `tests/test_f2_pendencias.py`.

## F3 · Alerta de atraso (#27)

Como gestor do contrato, quero ver quais ordens passaram do prazo sem entrega, para cobrar a contratada e registrar a ocorrência.

Regra: a ordem está atrasada quando hoje (no horário de Brasília) já passou do prazo e o status ainda é "emitida". Os dias de atraso são hoje menos o prazo. Ordem em demanda de correção não conta como atrasada pelo prazo original.

Critérios de aceitação:

1. Dada uma OS emitida com prazo ontem, quando o gestor abre a lista, então ela aparece como "Atrasada há 1 dia".
2. Dada uma OS emitida com prazo hoje, então ela ainda não está atrasada.
3. Dada uma OS com prazo ontem, mas já em "recebimento provisório" ou em "demanda de correção", então ela não aparece como atrasada.
4. O painel mostra o contador "Atrasadas", e a lista tem o filtro "Só atrasadas".

Os testes estão em `tests/test_f3_atraso.py`.

A vigência do contrato e o prazo de entrega são coisas diferentes. Se o prazo escolhido está fora da vigência, a ordem é bloqueada na emissão. Se uma ordem já foi emitida e a entrega passa do prazo, ela aparece como atrasada enquanto segue com status Emitida. A tela de pendências responde a outra pergunta: qual papel pode agir agora?
