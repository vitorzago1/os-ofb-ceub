# Gestão do projeto (Kit A01 a A12)

Plano Simplificado de Gerenciamento da Release 2.0 "Saldo, prazos e pendências", no formato do Kit de Artefatos da Aula 10. Gerente do projeto: Felipe Moura.

A planilha do Kit, preenchida, está em [Kit_Artefatos_OS_OFB_2.0.xlsx](Kit_Artefatos_OS_OFB_2.0.xlsx). Os arquivos abaixo trazem o mesmo conteúdo em texto, para ler direto no GitHub.

| Fase | Artefato | Onde está |
| --- | --- | --- |
| Iniciação | A01 Termo de Abertura | [A01_TAP.md](A01_TAP.md) |
| Iniciação | A02 Partes interessadas | [plano.md](plano.md#a02-partes-interessadas) |
| Planejamento | A03 EAP, A04 Cronograma, A05 Estimativas, A06 RACI, A07 Riscos e A08 Comunicação | [plano.md](plano.md) |
| Execução | Quadro Kanban | aba Kanban da planilha (foto de 04/12) |
| Monitoramento e controle | A09 Status e burndown | [A09_status.md](A09_status.md) |
| Monitoramento e controle | A10 Mudanças | [A10_mudancas.md](A10_mudancas.md) |
| Encerramento | A11 Aceite | [A11_aceite.md](A11_aceite.md) |
| Encerramento | A12 Lições aprendidas | [A12_licoes.md](A12_licoes.md) |

## Abordagem: híbrida

A data e os marcos eram fixos: apresentação em 07/12 e envio no AVA até 07/12, às 23:59. Por isso eles foram planejados com antecedência: Termo de Abertura, EAP, cronograma com caminho crítico e estimativas com reserva. O trabalho de cada dia é puxado por um quadro Kanban, com limite de itens em andamento. É a abordagem híbrida de Sommerville (2018, seção 23.2): plano para o que é fixo e agilidade no dia a dia. Sprints não cabem em seis dias.

## Situação em 04/12/2026, à tarde

- **Construção feita, esperando aprovação:** F1, F2, F3, os defeitos e a documentação estão em pull requests com o pipeline verde (#24 e #28 a #33). Nenhum foi aprovado ainda. O #34 (este plano e as fichas) foi juntado sem aprovação na branch do #33 e é revisado junto com ele (lição L1).
- **Burndown:** o trabalho pronto para revisão caiu para 12,3 h restantes, abaixo da linha ideal; o trabalho na `main` está em 62,7 h, acima dela. A diferença é a fila de aprovação ([A09](A09_status.md)).
- **Maior risco agora:** R10, a fila de aprovação. Sem os merges não sai a tag `v2.0.0-rc1`, e sem ela não há teste de retomada no sábado.

## Como estes documentos foram feitos

Redigidos em 04/12 com a ferramenta de IA (Claude Code), a partir do plano de 01/12 que está no documento da proposta (Termo de Abertura, EAP, estimativas, cronograma, RACI e riscos) e das datas reais do repositório: commits, pull requests, issues e execuções do pipeline. Nada foi retrodatado. A mudança está no [A10](A10_mudancas.md) (M05), e o uso da ferramenta, na seção "Uso de inteligência artificial" do [README](../../README.md).
