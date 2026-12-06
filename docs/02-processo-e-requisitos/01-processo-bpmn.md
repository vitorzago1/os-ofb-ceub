# Processo em BPMN: antes e depois

O processo de fiscalização de uma OS/OFB vai da emissão até o pagamento. Aqui ele aparece em dois momentos: como era na v1.0.0 (antes) e como ficou na Release 2.0 (depois). Como o processo é longo, ele foi dividido em duas partes ligadas pelo evento de link "A". A parte 1 vai da emissão até a avaliação de aderência e é a que muda. A parte 2 vai do recebimento definitivo até o pagamento e é igual nas duas versões.

Cada raia é um papel do sistema: gestor do contrato, contratada, fiscal técnico ou requisitante e fiscal administrativo. A contratada ficou como raia, e não como outro pool, porque ela mesma registra no sistema a entrega, a correção e a nota fiscal.

## Antes (v1.0.0)

![BPMN antes, parte 1: emissão, entrega, recebimento provisório e avaliações, sem conferência na emissão](bpmn/as-is-parte1.svg)

![BPMN, parte 2: recebimento definitivo, glosa, faturamento, nota fiscal, regularidades e pagamento](bpmn/parte2.svg)

Os três problemas que a 2.0 resolve:

1. A tarefa "Emitir OS/OFB" não conferia nada: dava para emitir acima do valor do contrato, com prazo no passado ou num contrato vencido.
2. O prazo existia, mas nada acontecia quando ele vencia.
3. Cada papel tinha que procurar, no meio de todas as ordens, as que dependiam dele.

## Depois (Release 2.0)

![BPMN depois, parte 1: em laranja, o gateway de saldo e vigência antes de emitir e o evento de prazo vencido que leva à cobrança](bpmn/to-be-parte1.svg)

A parte 2 não mudou. O que mudou está em laranja:

- Antes de emitir, o gestor prepara a ordem e passa pelo gateway "Cabe no saldo e na vigência?". Se não cabe, o sistema recusa e diz o motivo, e o gestor ajusta e tenta de novo (F1).
- "Prazo vencido" é um evento de tempo preso na tarefa "Entregar objeto". Ele não interrompe a tarefa (a contratada ainda pode entregar), mas abre para o gestor o caminho "Cobrar a contratada" (F3).
- Minhas pendências (F2) é uma tela, não um passo do processo. Por isso ela aparece nos [casos de uso](../03-projeto-do-sistema/03-uml-casos-de-uso.md), e não aqui.

Os diagramas foram desenhados por um script (`bpmn/gerar_bpmn.py`) feito com ajuda da IA, seguindo a notação BPMN 2.0. Assim o desenho fica em texto no Git e muda junto com o código.
