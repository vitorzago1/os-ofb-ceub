# Processo de fiscalização da OS/OFB em BPMN: antes e depois

Este documento mostra o processo inteiro de fiscalização de uma OS/OFB, da emissão ao pagamento, em dois momentos: como era na v1.0.0 (as-is) e como ficou na Release 2.0 (to-be). O processo é longo demais para caber legível numa figura só, então ele foi dividido em duas partes ligadas pelo evento de link "A". A parte 1 vai da emissão até a avaliação de aderência e é a que muda na 2.0. A parte 2 vai do recebimento definitivo até o pagamento e é igual nas duas versões.

## Como ler os diagramas

| Símbolo | Nome no BPMN 2.0 | O que significa aqui |
| --- | --- | --- |
| Faixa vertical à esquerda com o título | Pool | O processo "Fiscalização da OS/OFB", como ele roda no sistema. |
| Faixas horizontais com o nome do papel | Raias (lanes) | Quem faz cada tarefa: gestor do contrato, contratada, fiscal técnico ou requisitante e fiscal administrativo. |
| Retângulo de cantos arredondados | Tarefa | Um passo que alguém faz. Quase todas viram um botão de ação na tela da ordem. |
| Círculo de borda fina | Evento de início | Onde o processo começa. |
| Círculo de borda grossa | Evento de fim | Onde um caminho termina: "Ordem paga" ou "Ocorrência registrada". |
| Losango com um X | Gateway exclusivo | Uma pergunta com uma saída para cada resposta; só uma saída é seguida. |
| Círculo duplo tracejado com relógio, preso na borda da tarefa | Evento de tempo de borda, não interruptivo | "Prazo vencido": quando o prazo passa, abre um caminho novo sem cancelar a tarefa. |
| Círculo duplo com seta (vazada ou cheia) e a letra A | Evento de link (captura e lançamento) | Liga o fim da parte 1 ao começo da parte 2. |
| Colchete com linha pontilhada | Anotação de texto | Uma observação sobre a tarefa, que não muda o fluxo. |
| Seta cheia | Fluxo de sequência | A ordem das tarefas. |

Em rosa está o que a Release 2.0 acrescentou.

## As-is: o processo na v1.0.0

![BPMN as-is, parte 1: emissão, entrega, recebimento provisório e avaliações, sem conferência na emissão](bpmn/as-is-parte1.svg)

![BPMN, parte 2: recebimento definitivo, glosa, faturamento, nota fiscal, regularidades e pagamento](bpmn/parte2.svg)

Os três problemas que a Release 2.0 ataca:

1. A tarefa **Emitir OS/OFB** não confere nada: dá para emitir acima do valor do contrato, com prazo no passado ou num contrato vencido (defeito D03).
2. O **prazo** da entrega existe, mas nenhum ponto do processo reage quando ele vence.
3. Cada papel precisa procurar, entre todas as ordens, as que dependem dele.

Cada problema virou uma história: F1, F3 e F2, nessa ordem ([mapa de requisitos](02-mapa-de-requisitos.md)).

## To-be: o processo na Release 2.0

![BPMN to-be, parte 1: em rosa, o gateway de saldo e vigência antes de emitir e o evento de prazo vencido que leva à cobrança](bpmn/to-be-parte1.svg)

A parte 2 não mudou: é a mesma figura do as-is.

O que mudou, em rosa no diagrama:

| Elemento BPMN | Onde | Regra | Como aparece no sistema |
| --- | --- | --- | --- |
| Tarefa "Preparar OS/OFB" e gateway exclusivo "Cabe no saldo e na vigência?" | raia do gestor, antes de "Emitir OS/OFB" | RN-01 e RN-02 (F1) | o formulário de emissão recusa a ordem e diz o motivo, como "Valor excede o saldo de R$ 5.000,00."; no "não", o gestor ajusta valor, prazo ou contrato e tenta de novo |
| Evento de tempo de borda, não interruptivo, "Prazo vencido" | preso à tarefa "Entregar objeto" | RN-05 (F3) | a ordem ganha o selo "Atrasada há N dias", entra no contador do painel e no filtro "Só atrasadas" |
| Tarefa "Cobrar a contratada" e fim "Ocorrência registrada" | raia do gestor | RN-05 (F3) | o gestor acha a ordem pelo painel; a cobrança em si continua fora do sistema |

O evento de prazo é **não interruptivo** (borda tracejada): quando o prazo vence, a tarefa "Entregar objeto" continua aberta e a contratada ainda pode entregar. O evento só abre, em paralelo, o caminho da cobrança.

## O processo completo, passo a passo

A tabela liga cada tarefa do BPMN ao botão de ação e ao status do sistema (`workflow.py`). O administrador pode fazer qualquer passo e por isso não tem raia própria.

| # | Tarefa no BPMN | Raia | Quem pode no sistema | Botão de ação | Status depois |
| --- | --- | --- | --- | --- | --- |
| 0 | Preparar e emitir OS/OFB | Gestor do contrato | gestor do contrato | Emitir (formulário) | Emitida |
| 1 | Entregar objeto | Contratada | contratada | Objeto entregue | Recebimento provisório |
| 2 | Receber provisório | Fiscal técnico ou requisitante | só o fiscal técnico | Recebimento provisório | Avaliação de qualidade |
| 3 | Avaliar qualidade → "Conforme?" | Fiscal técnico ou requisitante | fiscal técnico ou requisitante | Avaliação conforme / Não conformidade | Avaliação de aderência / Demanda de correção |
| 4 | Avaliar aderência → "Aderente?" | Fiscal administrativo | fiscal administrativo | Aderente / Não aderente | Recebimento definitivo / Demanda de correção |
| 5 | Corrigir a entrega | Contratada | contratada | Correção entregue | Recebimento provisório (volta ao passo 2) |
| 6 | Receber definitivo | Fiscal técnico ou requisitante | fiscal técnico ou requisitante | Recebimento definitivo | Glosa/sanção |
| 7 | Verificar glosa/sanção | Gestor do contrato | gestor ou fiscal administrativo | Glosa/sanção verificada | Faturamento |
| 8 | Autorizar faturamento | Gestor do contrato | gestor do contrato | Faturamento autorizado | Nota fiscal |
| 9 | Registrar nota fiscal | Contratada | contratada | Nota fiscal registrada | Regularidades |
| 10 | Conferir regularidades → "Documentos em dia?" | Fiscal administrativo | fiscal administrativo | Regularidades comprovadas / Pendência documental | Liquidação / Regularidades (fica no mesmo passo) |
| 11 | Registrar pagamento | Fiscal administrativo | fiscal administrativo | Pagamento registrado | Paga |

Duas tarefas têm mais de um papel possível. Como no BPMN cada tarefa fica numa raia só, elas têm uma anotação: "Receber provisório" é só do fiscal técnico, mesmo estando na raia que ele divide com o requisitante, e "Verificar glosa/sanção" também pode ser feita pelo fiscal administrativo.

## O que o diagrama não mostra

- **A evidência e a trilha.** Em todo passo de 1 a 11 é preciso escrever a evidência (de 5 a 4.000 caracteres), e o sistema grava o evento na trilha da ordem e na auditoria. Isso vale para todas as tarefas, então ficou fora do desenho para não repetir o mesmo símbolo onze vezes.
- **As outras recusas da emissão.** Além do saldo e da vigência, a emissão também é recusada com contrato vencido e com número de OS/OFB repetido (D06). No contrato vencido, "ajustar" quer dizer escolher outro contrato.
- **Quem resolve a pendência documental.** No sistema, a ordem fica em "Regularidades" até o fiscal administrativo comprovar os documentos; o contato com a contratada acontece fora do sistema.
- **Minhas pendências (F2).** Não é uma atividade do processo, é uma tela: mostra a cada papel as ordens em que ele tem uma ação, pela tabela de transições do `workflow.py`. Por isso o fiscal administrativo vê também as ordens em Glosa/sanção, e o requisitante não vê o recebimento provisório. A F2 está no diagrama de casos de uso, na pasta do [projeto do sistema](../03-projeto-do-sistema/README.md).

**Por que a contratada é uma raia e não outro pool.** A contratada é uma empresa de fora, mas age dentro do sistema: ela mesma marca a entrega, a correção e a nota fiscal. Por isso ficou como raia do mesmo pool. Se o desenho fosse só do órgão público, ela seria um pool separado, ligado por fluxos de mensagem.

## Como os diagramas foram feitos

Na primeira versão (PR #33), o processo estava em Mermaid, que o GitHub desenha direto na página. Na revisão de 05/12, vimos que o Mermaid só imita o BPMN: o gateway não tem o X, o evento de prazo era um nó solto em vez de um evento preso na borda da tarefa, e não havia pool. Como a rubrica pede o processo em BPMN ("Bizagi ou similar"), o diagrama foi redesenhado com os símbolos do BPMN 2.0.

As figuras são arquivos SVG gerados pelo script [gerar_bpmn.py](bpmn/gerar_bpmn.py), feito com a ajuda da ferramenta de IA (como diz o README). O motivo é o mesmo de antes: o desenho fica em texto, versionado no Git junto com o código, e muda no mesmo pull request que muda a regra. Para gerar de novo, na raiz do repositório:

```bash
python3 docs/02-processo-e-requisitos/bpmn/gerar_bpmn.py docs/02-processo-e-requisitos/bpmn
```

**Base legal.** Emitir acima do saldo seria executar além do valor contratado sem a alteração formal que a lei exige (Lei 14.133/2021, arts. 124 e 125). O atraso injustificado sujeita a contratada a multa de mora (art. 162). Os recebimentos provisório e definitivo estão no art. 140.

Referências: OBJECT MANAGEMENT GROUP. *Business Process Model and Notation (BPMN)*, versão 2.0, 2011. SOMMERVILLE (2018), cap. 5 (Modelagem de sistemas). BRASIL. Lei nº 14.133, de 1º de abril de 2021.
