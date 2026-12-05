# Gestão do projeto (Kit A01 a A12)

Plano Simplificado de Gerenciamento da Release 2.0 "Saldo, prazos e pendências", no formato do Kit de Artefatos da Aula 10. Gerente do projeto: Felipe Moura.

A planilha do Kit, preenchida, está em [Kit_Artefatos_OS_OFB_2.0.xlsx](Kit_Artefatos_OS_OFB_2.0.xlsx). Os arquivos abaixo trazem o mesmo conteúdo em texto, para ler direto no GitHub.

| Fase | Artefato | Onde está |
| --- | --- | --- |
| Iniciação | A01 Termo de Abertura | [A01_TAP.md](A01-termo-de-abertura.md) |
| Iniciação | A02 Partes interessadas | [plano.md](A02-partes-interessadas.md) |
| Planejamento | A03 EAP, A04 Cronograma, A05 Estimativas, A06 RACI, A07 Riscos e A08 Comunicação | [plano.md](README.md) |
| Execução | Quadro Kanban | aba Kanban da planilha (foto de 04/12) |
| Monitoramento e controle | A09 Status e burndown | [A09_status.md](A09-status-e-burndown.md) |
| Monitoramento e controle | A10 Mudanças | [A10_mudancas.md](A10-registro-de-mudancas.md) |
| Encerramento | A11 Aceite | [A11_aceite.md](A11-termo-de-aceite.md) |
| Encerramento | A12 Lições aprendidas | [A12_licoes.md](A12-licoes-aprendidas.md) |

## Abordagem: híbrida

A data e os marcos eram fixos: apresentação em 07/12 e envio no AVA até 07/12, às 23:59. Por isso eles foram planejados com antecedência: Termo de Abertura, EAP, cronograma com caminho crítico e estimativas com reserva. O trabalho de cada dia é puxado por um quadro Kanban, com limite de itens em andamento. É a abordagem híbrida de Sommerville (2018, seção 23.2): plano para o que é fixo e agilidade no dia a dia. Sprints não cabem em seis dias.

## Situação em 04/12/2026, à noite

- **Construção na `main`:** F1, F2, F3, os defeitos e a documentação entraram na `main` em 04/12, no fim da tarde, pelos PRs #24, #28, #29 e #35, com o pipeline verde, e saiu a tag `v2.0.0-rc1`. À noite, depois do teste de retomada, saiu a `v2.0.0` ([A10](A10-registro-de-mudancas.md), M08). Antes disso, os PRs #30 a #34 tinham sido juntados sem aprovação nas branches da pilha (lição L1), e o grupo passou a usar só a conta do GitHub do Vitor ([A10](A10-registro-de-mudancas.md), M06).
- **Burndown:** com os merges, o trabalho na `main` caiu para 8,3 h restantes, abaixo da linha ideal (23,5 h) ([A09](A09-status-e-burndown.md)).
- **Próximo passo:** o ensaio e o envio no AVA. O vídeo de reserva saiu do plano ([A10](A10-registro-de-mudancas.md), M09): a contingência da demonstração é o slide de Plano B. O teste de retomada foi feito pela ferramenta, num clone novo, e não por outra equipe (M08); se der tempo, ele é repetido com um colega.

## Como estes documentos foram feitos

Redigidos em 04/12 com a ferramenta de IA (Claude Code), a partir do plano de 01/12 que está no documento da proposta (Termo de Abertura, EAP, estimativas, cronograma, RACI e riscos) e das datas reais do repositório: commits, pull requests, issues e execuções do pipeline. Nada foi retrodatado. A mudança está no [A10](A10-registro-de-mudancas.md) (M05), e o uso da ferramenta, na seção "Uso de inteligência artificial" do [README](../../README.md).
