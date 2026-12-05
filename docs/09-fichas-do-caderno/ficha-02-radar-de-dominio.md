# Ficha 2: radar de domínio técnico

O que a equipe aprendeu e agora precisa dominar e justificar. Responsável: Felipe. Escala: 0 = não consigo explicar; 1 = explico com ajuda; 2 = aplico no projeto; 3 = aplico e justifico citando autor e evidência.

**Como foi feito:** avaliação feita pelo Vitor em 04/12, com a ferramenta de IA, a partir das evidências do repositório. Os outros integrantes não conferiram os níveis por falta de tempo ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M07); cada um confirma o próprio nível no ensaio de domingo. Os níveis são conservadores de propósito: quase toda a execução foi feita com a ferramenta de IA (M03 e M05), então "aplicar" aqui quer dizer decidir e saber explicar.

| Dimensão | Nível hoje | Meta para 07/12 | Evidência ou ação de melhoria |
| --- | --- | --- | --- |
| Método e processo | 2 | 3 | Abordagem híbrida aplicada: marcos fixos, Kit A01 a A12 e quadro Kanban ([gestão](../06-gerenciamento-do-projeto/README.md)). Ação: o Felipe explica no ensaio por que não cabem sprints em seis dias (Sommerville, seção 23.2). |
| Requisitos e rastreabilidade | 2 | 3 | Histórias com critérios Dado/Quando/Então (issues #25 a #27) e matriz regra → código → teste → PR ([rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md)). Ação: o Gabriel mostra a cadeia completa de uma regra, da história ao teste. |
| Projeto e arquitetura | 2 | 3 | Camadas, [ADR-001 a ADR-003](../07-sustentacao-e-encerramento/02-adrs/) e [UML](../03-projeto-do-sistema/README.md). Ação: o Matheus explica a alternativa descartada do ADR-002 sem ler. |
| Implementação e Git | 1 | 2 | O grupo pediu um fluxo de Git mais simples (M02), houve merges sem aprovação em 03/12 e 04/12 (lição L1), e desde 04/12 só a conta do Vitor mexe no repositório (M06). Ação: cada integrante explica no ensaio o caminho de um PR, seguindo o [GUIA_GIT.md](../04-ambiente-implementacao-e-versionamento/05-guia-git-passo-a-passo.md). |
| Qualidade e testes | 2 | 3 | 95 testes e 93% de cobertura; testes de caracterização escritos antes da refatoração (PR #28). Ação: o Vitor mostra um teste falhando antes da correção e passando depois. |
| Ambiente e integração contínua | 2 | 3 | Pipeline em todo push e PR; ambiente reproduzível (D01 e D07). Teste de retomada em 04/12, feito pela ferramenta num clone novo ([retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md), M08). Ação: repetir com um colega de outra equipe, se der tempo. |

## Respostas

**Competência mais consolidada e a prova disso:** qualidade e testes. Cada regra e cada defeito corrigido tem um teste com o código no nome (`test_rn01_*`, `test_d04_*`), e os testes de caracterização ficaram verdes antes e depois de tirar as regras do `app.py` (PR #28, lição L4).

**Competência prioritária para a próxima iteração:** implementação e Git. O grupo ainda depende de ajuda para branch e pull request: a lição L1 mostra merges sem aprovação em 03/12 e 04/12, e a saída foi concentrar o Git numa conta só (M06).

**Ação concreta, responsável e prazo:** no ensaio de domingo, 06/12, cada integrante explica o caminho de um PR do repositório (por exemplo, o #29: branch, commits, pipeline verde e merge), seguindo o GUIA_GIT.md. O Felipe conduz e anota quem ainda não sabe explicar.

## O que cada um estuda até o ensaio

Na arguição, qualquer integrante responde por qualquer parte. Por isso cada um prepara a frente que apresenta e confere a de outro no ensaio cruzado de domingo (risco R7).

| Integrante | Frente na apresentação | O que estudar | Como prova no ensaio |
| --- | --- | --- | --- |
| Felipe | Problema e gestão (slides 1 a 7, 20 e 21) | Kit A01 a A12: PERT, caminho crítico, riscos, burndown e IDP | Explica o burndown do A09 sem a cola |
| Gabriel | Processo, requisitos e projeto (slides 8 a 14) | BPMN antes e depois, MoSCoW, UML e a matriz da Ficha 3 | Responde às perguntas 1 e 10 do banco de perguntas |
| Matheus | Demonstração e arquitetura (slides 15 a 17) | F1, F2 e F3 no código (`services.py` e `workflow.py`) e os ADRs | Faz a demonstração e mostra onde a RN-01 está no código |
| Vitor | Testes, pipeline e release (slides 18 e 19) | Pipeline, cobertura, tags e roteiro de retomada | Mostra o pipeline de um PR e explica o que ele roda |

Referência: PRESSMAN e MAXIM (2021), prática profissional e princípios que orientam o trabalho de engenharia.
