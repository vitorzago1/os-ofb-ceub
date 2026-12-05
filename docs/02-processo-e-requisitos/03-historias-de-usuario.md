# Histórias de usuário da Release 2.0

As três melhorias da Release 2.0 foram escritas como histórias de usuário, no formato "como [papel], quero [ação], para [benefício]". Cada uma tem as regras de negócio que ela cria e critérios de aceitação no formato Dado, Quando, Então. Um critério bem escrito já diz qual teste fazer: os valores do critério viram os valores do teste.

O texto das histórias, das regras e dos critérios é o mesmo das issues [#25](https://github.com/vitorzago1/os-ofb-ceub/issues/25), [#26](https://github.com/vitorzago1/os-ofb-ceub/issues/26) e [#27](https://github.com/vitorzago1/os-ofb-ceub/issues/27), abertas em 04/12; aqui só mudou a formatação. A coluna "Teste que confere" foi acrescentada a partir dos arquivos de teste e da [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md).

| História | Papel | Prioridade | Marco | Implementada em | Issue no GitHub |
| --- | --- | --- | --- | --- | --- |
| F1 · Saldo e vigência na emissão de OS/OFB | gestor do contrato | Must | It2 · Construção | PR #29, na `main` em 04/12 | #25, fechada |
| F2 · Minhas pendências | fiscal técnico | Must | It2 · Construção | PR #30, na `main` em 04/12 pelo PR #29 | #26, fechada à mão em 04/12 (ver a nota no [backlog](04-backlog-moscow.md)) |
| F3 · Alerta de atraso | gestor do contrato | Must | It2 · Construção | PR #31, na `main` em 04/12 pelo PR #29 | #27, fechada à mão em 04/12 (ver a nota no [backlog](04-backlog-moscow.md)) |

## F1 · Saldo e vigência na emissão de OS/OFB (issue #25)

**História:** como gestor do contrato, quero que o sistema bloqueie OS/OFB acima do saldo ou fora da vigência, para não comprometer mais do que o contrato permite.

**Regras**

- **RN-01:** o valor da nova ordem não pode passar do saldo. Saldo = valor total do contrato − soma das OS/OFB já emitidas nele.
- **RN-02:** o prazo precisa ficar entre max(hoje, início da vigência) e o fim da vigência. Contrato vencido não recebe ordem nova.
- **RN-03:** ao editar um contrato, o valor total não pode ficar abaixo do comprometido, e a vigência não pode terminar antes do maior prazo já emitido.

**Critérios de aceitação**

| # | Critério | Teste que confere |
| --- | --- | --- |
| 1 | Dado um contrato de R$ 250.000 com R$ 200.000 emitidos, quando o gestor emite uma OS de R$ 50.000, então ela é gravada e o saldo vai a R$ 0,00. | `test_rn01_valor_igual_ao_saldo_passa`, `test_rn01_emissao_dentro_do_saldo_grava` |
| 2 | Dado o mesmo contrato, quando a OS é de R$ 50.000,01, então nada é gravado e aparece "Valor excede o saldo de R$ 50.000,00". | `test_rn01_valor_acima_do_saldo_e_bloqueado`, `test_rn01_emissao_acima_do_saldo_nao_grava_e_mostra_o_aviso` |
| 3 | Dado um contrato válido até 31/12/2026, quando o prazo é 15/01/2027, então a emissão é bloqueada. | `test_rn02_prazo_igual_ao_fim_passa_e_o_dia_seguinte_bloqueia` |
| 4 | Dado um contrato com R$ 200.000 comprometidos, quando o gestor muda o valor total para R$ 199.999,99, então nada é gravado. | `test_rn03_reducao_abaixo_do_comprometido_e_bloqueada`, `test_rn03_edicao_abaixo_do_comprometido_nao_grava` |

**Telas:** a lista de contratos ganha as colunas Comprometido e Saldo; o formulário de emissão mostra o saldo de cada contrato. Teste: `test_lista_de_contratos_mostra_comprometido_e_saldo` e os passos 1 a 3 de `test_roteiro_demo`.

**Base legal:** Lei 14.133/2021, art. 125 c/c art. 124, I.

## F2 · Minhas pendências (issue #26)

**História:** como fiscal técnico, quero ver numa tela só as ordens que esperam uma ação minha, para não deixar nenhuma parada.

**Regra RN-04:** uma ordem é pendência de um papel quando o status atual tem, no TRANSITIONS, pelo menos uma ação permitida a esse papel. Ordem paga nunca é pendência. A pendência é do papel, não da pessoa (limitação ligada ao D08, registrada no README).

**Critérios de aceitação**

| # | Critério | Teste que confere |
| --- | --- | --- |
| 1 | Dada uma ordem em "recebimento provisório", quando o fiscal técnico abre Minhas pendências, então ela aparece. Para a contratada, não aparece. | `test_rn04_recebimento_provisorio_aparece_so_para_o_fiscal_tecnico` |
| 2 | Dada uma ordem "emitida", quando a contratada abre a tela, então ela aparece com a ação "Objeto entregue". | `test_rn04_contratada_ve_a_acao_objeto_entregue` |
| 3 | O menu mostra "Minhas pendências (N)", com N igual ao total da tela. | `test_rn04_menu_mostra_o_total_de_pendencias` |
| 4 | Ordenação por prazo, com as atrasadas primeiro. Para o admin, a tela se chama "Todas em aberto". | `test_rn04_ordenacao_pelo_prazo_mais_proximo`, `test_rn05_atrasadas_vem_primeiro_nas_pendencias`, `test_rn04_admin_ve_todas_em_aberto` |

A regra inteira, papel por papel, é conferida por `test_rn04_pendencias_por_papel`, que roda uma vez para cada um dos 6 papéis com uma ordem em cada status. O passo 5 de `test_roteiro_demo` usa a tela na demonstração.

**Base legal:** Lei 14.133/2021, art. 117; IN SGD/ME nº 94/2022, art. 2º, V.

## F3 · Alerta de atraso (issue #27)

**História:** como gestor do contrato, quero ver quais ordens passaram do prazo sem entrega, para cobrar a contratada e registrar a ocorrência.

**Regra RN-05:** a ordem está atrasada quando a data de hoje (horário de Brasília) passou do prazo e o status ainda é "emitida". Dias de atraso = hoje − prazo. Ordem em demanda de correção não conta como atrasada pelo prazo original.

**Critérios de aceitação**

| # | Critério | Teste que confere |
| --- | --- | --- |
| 1 | Dada uma OS emitida com prazo ontem, quando o gestor abre a lista, então ela aparece como "Atrasada há 1 dia". | `test_rn05_emitida_vencida_esta_atrasada`, `test_rn05_lista_mostra_atrasada_ha_1_dia` |
| 2 | Dada uma OS emitida com prazo hoje, então ela ainda não está atrasada. | `test_rn05_prazo_hoje_ainda_nao_esta_atrasada` |
| 3 | Dada uma OS com prazo ontem, mas já em "recebimento provisório" ou em "demanda de correção", então ela não aparece como atrasada. | `test_rn05_entregue_nao_esta_atrasada` (roda para recebimento provisório, demanda de correção e paga) |
| 4 | O painel mostra o contador "Atrasadas", e a lista tem o filtro "Só atrasadas". | `test_rn05_painel_conta_as_atrasadas`, `test_rn05_filtro_so_atrasadas` |

O passo 4 de `test_roteiro_demo` confere o contador e o filtro com os dados da demonstração.

**Base legal:** Lei 14.133/2021, art. 162.

## Onde as histórias aparecem nos outros documentos

- No [BPMN](01-processo-bpmn.md): a F1 é o gateway antes de "Emitir OS/OFB", e a F3 é o evento de prazo vencido. A F2 é uma tela, não uma atividade, e por isso fica nos casos de uso.
- No [mapa de requisitos](02-mapa-de-requisitos.md): problema, história, regra, teste e defeitos tratados junto.
- No [backlog MoSCoW](04-backlog-moscow.md): a prioridade de cada história e o que ficou de fora.

Referência: SOMMERVILLE (2018), cap. 4 (Engenharia de requisitos).
