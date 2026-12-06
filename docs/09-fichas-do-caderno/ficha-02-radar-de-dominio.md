# Ficha 2 · Radar de domínio técnico

**Ficha 2 de 10** · Tema: radar de domínio técnico · Responsável: Felipe · Situação em 04/12/2026

*O que vocês aprenderam, agora precisam dominar e justificar.*

Escala: 0 = não consigo explicar; 1 = explico com ajuda; 2 = aplico no projeto; 3 = aplico e justifico citando autor e evidência.

**Como foi preenchida:** a avaliação foi feita pelo Vitor em 04/12, com a ferramenta de IA, a partir das evidências do repositório. Os outros integrantes não conferiram os níveis por falta de tempo ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M07); cada um confirma o próprio nível no ensaio de domingo. Os níveis são conservadores de propósito: quase toda a execução foi feita com a ferramenta de IA (M03 e M05), então "aplicar" aqui quer dizer decidir e saber explicar. O ☒ marca o nível de hoje; a meta para 07/12 está na última coluna.

| Dimensão | 0 | 1 | 2 | 3 | Evidência ou ação de melhoria |
| --- | :---: | :---: | :---: | :---: | --- |
| Método e processo | ☐ | ☐ | ☒ | ☐ | Abordagem híbrida aplicada: marcos fixos, Kit A01 a A12 e quadro Kanban ([gestão](../06-gerenciamento-do-projeto/README.md)). Ação: o Felipe estuda e explica na arguição por que não cabem sprints em seis dias (Sommerville, seção 23.2). Meta para 07/12: 3. |
| Requisitos e rastreabilidade | ☐ | ☐ | ☒ | ☐ | Histórias com critérios Dado/Quando/Então (issues #25 a #27) e matriz regra → código → teste → PR ([Ficha 3](ficha-03-matriz-de-rastreabilidade.md) e [matriz completa](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md)). Ação: o Gabriel mostra a cadeia completa de uma regra, da história ao teste. Meta para 07/12: 3. |
| Projeto e arquitetura | ☐ | ☐ | ☒ | ☐ | Camadas, [ADR-001 a ADR-003](../07-sustentacao-e-encerramento/02-adrs/) e [UML](../03-projeto-do-sistema/README.md). Ação: o Matheus explica sem ler a alternativa descartada do ADR-002. Meta para 07/12: 3. |
| Implementação e Git | ☐ | ☒ | ☐ | ☐ | O grupo pediu um fluxo de Git mais simples (M02), houve merges sem aprovação em 03/12 e 04/12 (lição L1), e desde 04/12 só a conta do Vitor mexe no repositório (M06). Ação: cada integrante estuda sozinho o caminho de um PR (M11), seguindo o [guia de Git](../04-ambiente-implementacao-e-versionamento/05-guia-git-passo-a-passo.md). Meta para 07/12: 2. |
| Qualidade e testes | ☐ | ☐ | ☒ | ☐ | 95 testes e 93% de cobertura; testes de caracterização escritos antes da refatoração (PR #28). Ação: o Vitor mostra um teste falhando antes da correção e passando depois. Meta para 07/12: 3. |
| Ambiente e integração contínua | ☐ | ☐ | ☒ | ☐ | Pipeline a cada push na `main` e a cada PR; ambiente reproduzível (D01 e D07). Teste de retomada em 04/12, feito pela ferramenta de IA num clone novo, e não por outra equipe ([roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md), M08). Ação: repetir o teste com um colega de outra equipe, se der tempo. Meta para 07/12: 3. |

> **Falta:** a confirmação, por cada integrante (Felipe, Gabriel e Matheus), do próprio nível em cada dimensão. Os níveis acima são a avaliação do Vitor (M07). O pedido foi feito por mensagem em 05/12 (M11); se algum nível mudar, a tabela é atualizada.

**Competência mais consolidada e a prova disso:** qualidade e testes. Cada regra e cada defeito corrigido tem um teste com o código no nome (`test_rn01_*`, `test_d04_*`), e os testes de caracterização ficaram verdes antes e depois de tirar as regras do `app.py` (PR #28, lição L4).

**Competência prioritária para a próxima iteração:** implementação e Git. O grupo ainda depende de ajuda para branch e pull request: a lição L1 mostra merges sem aprovação em 03/12 e 04/12, e a saída foi concentrar o Git numa conta só (M06).

**Ação concreta, responsável e prazo:** até domingo, 06/12, cada integrante estuda sozinho o caminho de um PR do repositório (por exemplo, o #29: branch, commits, pipeline verde e merge), seguindo o guia de Git. Sem ensaio em grupo (M11), a prova é a arguição de 07/12.

## O que cada um estuda até a defesa

Na arguição, qualquer integrante responde por qualquer parte. Por isso cada um prepara a frente que apresenta e estuda também a do par de apoio. O ensaio é individual (M11; risco R7).

| Integrante | Frente na apresentação | O que estudar | Como prova na arguição |
| --- | --- | --- | --- |
| Felipe | Problema e gestão (slides 1 a 8, 23 e 24) | Kit A01 a A12: PERT, caminho crítico, riscos, burndown e IDP | Explica o burndown do A09 sem a cola |
| Gabriel | Processo, requisitos e projeto (slides 9 a 14) | BPMN antes e depois, MoSCoW, UML e a matriz da [Ficha 3](ficha-03-matriz-de-rastreabilidade.md) | Responde às perguntas 1 e 10 do banco de perguntas |
| Matheus | Telas, demonstração e arquitetura (slides 15 a 18) | F1, F2 e F3 no código (`services.py` e `workflow.py`) e os ADRs | Faz a demonstração e mostra onde a RN-01 está no código |
| Vitor | Testes, pipeline, release e sustentação (slides 19 a 22) | Pipeline, cobertura, tags e roteiro de retomada | Mostra o pipeline de um PR e explica o que ele roda |

Referência: PRESSMAN e MAXIM (2021), prática profissional e princípios que orientam o trabalho de engenharia.
