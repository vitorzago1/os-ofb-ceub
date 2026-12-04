# Ficha 2: radar de domínio técnico

O que a equipe aprendeu e agora precisa dominar e justificar. Responsável: Felipe. Escala: 0 = não consigo explicar; 1 = explico com ajuda; 2 = aplico no projeto; 3 = aplico e justifico citando autor e evidência.

**Como foi feito:** autoavaliação da equipe em 04/12, a partir das evidências do repositório. Os níveis são conservadores de propósito: quase toda a execução foi feita com a ferramenta de IA ([A10](../gestao/A10_mudancas.md), M03 e M05), então "aplicar" aqui quer dizer decidir, revisar e saber explicar. Cada integrante confere o nível antes do envio no AVA e corrige onde discordar.

| Dimensão | Nível hoje | Meta para 07/12 | Evidência ou ação de melhoria |
| --- | --- | --- | --- |
| Método e processo | 2 | 3 | Abordagem híbrida aplicada: marcos fixos, Kit A01 a A12 e quadro Kanban ([gestão](../gestao/README.md)). Ação: o Felipe explica no ensaio por que não cabem sprints em seis dias (Sommerville, seção 23.2). |
| Requisitos e rastreabilidade | 2 | 3 | Histórias com critérios Dado/Quando/Então (issues #25 a #27) e matriz regra → código → teste → PR ([rastreabilidade](../rastreabilidade.md)). Ação: o Gabriel mostra a cadeia completa de uma regra, da história ao teste. |
| Projeto e arquitetura | 2 | 3 | Camadas, [ADR-001 a ADR-003](../adr/) e [UML](../diagramas/uml.md). Ação: o Matheus explica a alternativa descartada do ADR-002 sem ler. |
| Implementação e Git | 1 | 2 | O grupo pediu um fluxo de Git mais simples (A10, M02) e houve dois merges sem aprovação, em 03/12 e 04/12 (lição L1). Ação: cada integrante aprova um PR sozinho, seguindo o [GUIA_GIT.md](../../GUIA_GIT.md). |
| Qualidade e testes | 2 | 3 | 95 testes e 93% de cobertura; testes de caracterização escritos antes da refatoração (PR #28). Ação: o Vitor mostra um teste falhando antes da correção e passando depois. |
| Ambiente e integração contínua | 2 | 3 | Pipeline em todo push e PR; ambiente reproduzível (D01 e D07). Ação: teste de retomada com um colega de outra equipe ([retomada](../retomada.md)). |

## Respostas

**Competência mais consolidada e a prova disso:** qualidade e testes. Cada regra e cada defeito corrigido tem um teste com o código no nome (`test_rn01_*`, `test_d04_*`), e os testes de caracterização ficaram verdes antes e depois de tirar as regras do `app.py` (PR #28, lição L4).

**Competência prioritária para a próxima iteração:** implementação e Git. O grupo ainda depende de ajuda para branch, pull request e aprovação: a lição L1 mostra dois merges feitos sem aprovação, o segundo já depois do combinado.

**Ação concreta, responsável e prazo:** cada integrante aprova pelo menos um PR sozinho, seguindo o passo a passo do GUIA_GIT.md, até sábado, 05/12, às 10h. É também a ação do risco R10. O Felipe acompanha e avisa no chat do grupo quem ainda não aprovou.

## O que cada um estuda até o ensaio

Na arguição, qualquer integrante responde por qualquer parte. Por isso cada um prepara a frente que apresenta e confere a de outro no ensaio cruzado de domingo (risco R7).

| Integrante | Frente na apresentação | O que estudar | Como prova no ensaio |
| --- | --- | --- | --- |
| Felipe | Problema e gestão (slides 1 a 7, 20 e 21) | Kit A01 a A12: PERT, caminho crítico, riscos, burndown e IDP | Explica o burndown do A09 sem a cola |
| Gabriel | Processo, requisitos e projeto (slides 8 a 14) | BPMN antes e depois, MoSCoW, UML e a matriz da Ficha 3 | Responde às perguntas 1 e 10 do banco de perguntas |
| Matheus | Demonstração e arquitetura (slides 15 a 17) | F1, F2 e F3 no código (`services.py` e `workflow.py`) e os ADRs | Faz a demonstração e mostra onde a RN-01 está no código |
| Vitor | Testes, pipeline e release (slides 18 e 19) | Pipeline, cobertura, tags e roteiro de retomada | Mostra o pipeline de um PR e explica o que ele roda |

Referência: PRESSMAN e MAXIM (2021), prática profissional e princípios que orientam o trabalho de engenharia.
