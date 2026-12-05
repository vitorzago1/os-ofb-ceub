# 06 · Gerenciamento do projeto

Plano Simplificado de Gerenciamento da Release 2.0 "Saldo, prazos e pendências", no formato do Kit de Artefatos da Aula 10 (A01 a A12). Gerente do projeto: Felipe Moura. Grupo: Felipe Moura, Gabriel Guimarães, Matheus Santiago e Vitor Zago.

A planilha do Kit, preenchida, tem todas as abas do modelo do professor. Os arquivos `.md` trazem o mesmo conteúdo em texto, para ler direto no GitHub.

## Arquivos desta pasta, em ordem

| Arquivo | O que tem | Fase |
| --- | --- | --- |
| [A01 · Termo de Abertura](A01-termo-de-abertura.md) | Por que o projeto existe, objetivo, escopo, marcos e quem decide | Iniciação |
| [A02 · Partes interessadas](A02-partes-interessadas.md) | Quem tem poder e interesse no projeto, e o que cada um precisa saber | Iniciação |
| [A03 · EAP](A03-eap.md) | Todo o trabalho dividido em pacotes de entrega, com critério de aceitação e responsável | Planejamento |
| [A04 · Cronograma e caminho crítico](A04-cronograma.md) | Tarefas A a T, dependências, datas, gráfico de barras, caminho crítico e marcos | Planejamento |
| [A05 · Estimativas](A05-estimativas.md) | Horas por tarefa (PERT), contingência de 30%, capacidade, reserva e cone da incerteza | Planejamento |
| [A06 · Responsabilidades e RACI](A06-raci.md) | Papel de cada integrante e matriz RACI | Planejamento |
| [A07 · Riscos](A07-riscos.md) | R1 a R10, com dono, indicador e situação em 04/12 | Planejamento e controle |
| [A08 · Comunicação](A08-comunicacao.md) | Quem avisa o quê, a quem, quando e por qual canal | Planejamento |
| [A09 · Status, burndown e valor agregado](A09-status-e-burndown.md) | Planejado contra feito, dia a dia: burndown, VP, VA e IDP | Monitoramento e controle |
| [A10 · Registro de mudanças](A10-registro-de-mudancas.md) | Mudanças M01 a M09, com impacto e decisão | Monitoramento e controle |
| [A11 · Termo de aceite](A11-termo-de-aceite.md) | O que precisa estar pronto para encerrar e o pedido de aceite ao professor | Encerramento |
| [A12 · Lições aprendidas](A12-licoes-aprendidas.md) | Lições L1 a L5: o que repetir e o que evitar | Encerramento |
| [Quadro Kanban](quadro-kanban.md) | Foto do quadro em 04/12, à noite, com o limite de WIP e a evidência de cada card | Execução |
| [Kit_Artefatos_OS_OFB_2.0.xlsx](Kit_Artefatos_OS_OFB_2.0.xlsx) | A planilha do Kit preenchida: abas A01 a A12 e Kanban | Todas |
| [burndown.svg](burndown.svg) | O gráfico de burndown usado no A09 | Monitoramento e controle |

## O que a rubrica pede e onde está

| A rubrica pede (critério 6) | Onde está |
| --- | --- |
| Plano Simplificado completo (A01 a A12) | Arquivos A01 a A12 e a planilha do Kit |
| Caminho crítico | [A04](A04-cronograma.md), seção "Caminho crítico e folgas" |
| Riscos com responsável e indicador | [A07](A07-riscos.md), colunas "Dono" e "Indicador" |
| Burndown ou valor agregado | [A09](A09-status-e-burndown.md): os dois |
| Quadro coerente com o repositório | [Quadro Kanban](quadro-kanban.md), com o link de cada card e o que ainda não bate |
| Abordagem justificada | Seção abaixo |

## Abordagem: híbrida

O grupo escolheu uma abordagem híbrida, que junta plano e agilidade. É a abordagem híbrida de Sommerville (2018, seção 23.2): plano para o que é fixo e agilidade no dia a dia.

- **Plano para o que é fixo.** A data e os marcos não mudam: apresentação em 07/12 e envio no AVA até 07/12, às 23:59. Por isso eles foram planejados com antecedência: Termo de Abertura, EAP, cronograma com caminho crítico e estimativas com reserva.
- **Agilidade no dia a dia.** O trabalho de cada dia é puxado por um quadro Kanban, com limite de itens em andamento (WIP).
- **Por que não sprints:** sprints não cabem em seis dias.

## Situação em 04/12/2026, à noite

- **Construção na `main`:** F1, F2, F3, os defeitos e a documentação entraram na `main` em 04/12, no fim da tarde, pelos PRs #24, #28, #29 e #35, com o pipeline verde, e saiu a tag `v2.0.0-rc1`. À noite, depois do teste de retomada, saiu a `v2.0.0` ([A10](A10-registro-de-mudancas.md), M08).
- **Antes disso:** os PRs #30 a #34 tinham sido juntados sem aprovação nas branches da pilha (lição L1), e o grupo passou a usar só a conta do GitHub do Vitor ([A10](A10-registro-de-mudancas.md), M06).
- **Burndown:** no fim do dia, o trabalho restante caiu para 8,3 h, abaixo da linha ideal (23,5 h). VA 62,1 h contra VP 53,8 h: IDP 1,15 ([A09](A09-status-e-burndown.md)).
- **Teste de retomada:** feito pela ferramenta, num clone novo, e não por outra equipe (M08). Se der tempo, ele é repetido com um colega.
- **Próximo passo:** o ensaio e o envio no AVA. O vídeo de reserva saiu do plano ([A10](A10-registro-de-mudancas.md), M09): a contingência da demonstração é o slide de Plano B.

## Como estes documentos foram feitos

Os documentos foram redigidos em 04/12 com a ferramenta de IA (Claude Code), a partir do plano de 01/12 que está no documento da proposta (Termo de Abertura, EAP, estimativas, cronograma, RACI e riscos) e das datas reais do repositório: commits, pull requests, issues e execuções do pipeline. Nada foi retrodatado. A mudança está no [A10](A10-registro-de-mudancas.md) (M05); o Felipe continua apresentando e respondendo pela gestão. O uso da ferramenta está na seção "Uso de inteligência artificial" do [README](../../README.md).

Na noite de 04/12, a pasta `docs/` foi reorganizada pelos oito critérios do PI. A planilha do Kit é anterior a isso e ainda cita os caminhos antigos: `docs/gestao/` é esta pasta, `docs/gestao/plano.md` virou os arquivos A02 a A08, e `docs/retomada.md` é o [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md).
