# Linha do tempo (Ficha 1)

O Ciclo 1 aconteceu nas aulas. No Ciclo 2, a gente usou o que aprendeu para montar o Projeto Integrador. Para reconstituir as datas do Ciclo 2, consultamos commits, PRs, issues e tags no GitHub. A Ficha 1 no modelo do professor está em [ficha-01](../09-fichas-do-caderno/ficha-01-jornada-do-ciclo-1.md).

## Ciclo 1: as aulas (27/07 a 03/11)

O Ciclo 1 foi feito em sala e no AVA, em cima do OS/OFB do professor. As datas são as das entregas do Vitor no AVA.

- 27/07, U1 (visão geral): expectativas e ideias de projeto. Daqui veio o que o sistema tem que garantir: uma trilha de fiscalização confiável, sem ordem acima do saldo do contrato.
- 03/08, U2 (modelos de processo): resenha do Manifesto Ágil e dos modelos de processo. Isso virou a abordagem híbrida do PI.
- 02/09, U3 (requisitos): BPMN e board de requisitos. Isso virou o BPMN, as histórias e o backlog do Ciclo 2.
- Em sala, U4 (projeto do sistema): estudo da arquitetura do OS/OFB. As regras da esteira ficavam dentro das rotas do `app.py`.
- 03/11, U5 e U6 (implementação e teste): o OS/OFB rodando no Mac e os 3 testes originais passando. O Vitor achou e corrigiu o defeito do `scrypt` (o Python 3.9 do macOS não tem o `hashlib.scrypt`).
- U7 (gestão): não tem entrega registrada no Ciclo 1. O Kit A01 a A12 foi preenchido no Ciclo 2.

Ainda falta: as entregas do Ciclo 1 do Felipe, do Gabriel e do Matheus no AVA, com data, e a data da aula da U4.

O defeito do `scrypt` é a ponte entre os dois ciclos: ele virou a issue #1 e foi corrigido no primeiro PR do Ciclo 2 (#23).

## Ciclo 2: o Projeto Integrador (01/12 a 07/12)

- 01/12: o código do professor entra no repositório, sem mudança, com a tag `v1.0.0`. O grupo define o tema, as regras e as prioridades. Os 22 defeitos viram as issues #1 a #22: o do `scrypt` o Vitor achou no Ciclo 1, e os outros 21 saíram de uma análise do código. Também sai o PR 0 (#23), pela conta do Vitor, com o ambiente em Python 3.12 e o pipeline no GitHub Actions.
- 02/12: nada entra na `main`, porque o PR 0 está esperando revisão. O Felipe e o Matheus entram no repositório à noite.
- 03/12: o Gabriel entra no repositório. O PR #23 entra na `main` pela conta do Matheus, com o merge antes da aprovação, e fecha as issues #1, #2 e #7. O grupo pede um fluxo de Git mais simples (PR #24) e pede que, dali em diante, as mudanças saiam pela conta do Vitor.
- 04/12, de manhã: as histórias F1, F2 e F3 viram as issues #25 a #27. Saem seis PRs em pilha: #28 (regras fora das rotas, com testes de caracterização), #29 (F1), #30 (F2), #31 (F3), #32 (defeitos de tela e `/health`) e #33 (documentação).
- 04/12, à tarde: o PR #34 traz o Kit A01 a A12 e as Fichas 1, 2, 9 e 10. Os PRs #30 a #34 são juntados pela conta do Gabriel, sem aprovação e fora de ordem. Depois disso, o grupo decide usar só a conta do Vitor e juntar só com o pipeline verde.
- 04/12, no fim da tarde: entram na `main` os PRs #24, #28, #29 (que já trazia F2, F3 e os defeitos de tela) e #35 (a documentação), e sai a tag `v2.0.0-rc1`. O teste de retomada é feito num clone novo, seguindo só o README (PR #36), e sai a tag `v2.0.0`, com o mesmo código.
- 04/12, à noite: o repositório fica público (PR #37), o vídeo de reserva da demonstração sai do plano (PR #38), a pasta `docs/` é organizada pelos critérios do PI (PR #39) e as issues já corrigidas são fechadas à mão (PR #40).
- 05/12: entram as pendências que não dependiam do grupo (PR #41), os slides em PDF (PR #42) e a revisão final (PR #43), com o plano para o sorteio e o envio no AVA pela conta do Vitor.
- 05/12 e 06/12: depois de ler a entrega, o grupo pediu uma versão mais simples, com menos tabelas e com a cara do grupo. Os textos, a planilha e os slides foram refeitos nessa versão (PR #44). Em 06/12, o Gabriel reescreveu os textos dos Word num tom mais informal e revisou a entrega com o Codex, e o Felipe pediu ajustes nos slides e revisou o pacote final. Esses pedidos entraram nos PRs #45 a #49. No fim do dia, o Plano B saiu do roteiro da demonstração (commit do Gabriel e PR #50).
- 06/12 (planejado): cada um ensaia a própria fala sozinho. A tarefa do AVA é individual, então cada um envia o mesmo pacote pela própria conta até 07/12.
- 07/12 (planejado): defesa com os quatro. Se o professor pedir para seguir o sorteio de 10/11, o Vitor apresenta em 07/12 e o Felipe, o Gabriel e o Matheus em 14/12.

O projeto avançou por etapas, e cada etapa virou um PR. Desde 01/12, a gente usou o Claude (Claude Code) como ferramenta de apoio no código, nos testes e nos textos, sempre pela conta do Vitor no GitHub. O grupo decidiu o tema, as regras e as prioridades e pediu as revisões de 05/12 e 06/12. O que cada um fez está no README, na parte sobre o uso de IA. As mudanças de plano estão no [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), e a ligação de cada regra com o código está na [matriz de rastreabilidade](02-matriz-de-rastreabilidade.md).
