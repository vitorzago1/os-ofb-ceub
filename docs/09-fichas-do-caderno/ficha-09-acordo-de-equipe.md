# Ficha 9 · Acordo de equipe e plano de iterações

Responsável: Felipe. Preenchida em 05/12/2026.

A entrega é do grupo, mas na defesa cada um responde por qualquer parte. A RACI completa está no [A06](../06-gerenciamento-do-projeto/A06-raci.md).

Os quatro integrantes participam da gestão do projeto. Cada pessoa acompanha a frente indicada no acordo abaixo.

| Integrante | Responsabilidade principal | Apoio | Evidência de contribuição |
| --- | --- | --- | --- |
| Felipe | Gerente do projeto. Acompanha o Kit A01 a A12, o quadro, os riscos e o status. | par do Gabriel | apresenta a gestão (slides 1 a 5 e 15). Os documentos de gestão foram feitos com apoio da IA, a partir do plano do grupo |
| Gabriel | processo, requisitos e projeto: BPMN, histórias, MoSCoW, UML e rastreabilidade | par do Felipe | merges dos PRs #30, #31, #32 e #34 pela conta dele em 04/12 (sem aprovação, virou lição); apresenta os slides 6 a 9 |
| Matheus | F1, F2, F3, camadas e ADRs | par do Vitor | merge e aprovação do PR 0 (#23) em 03/12; faz a demonstração e apresenta os slides 10 a 12 |
| Vitor | qualidade, ambiente e release: pipeline, testes, issues e tags | par do Matheus | achou o defeito do scrypt no Ciclo 1 (03/11); conduziu as mudanças com apoio da IA pela própria conta, fez os merges e as tags de 04/12 e apresenta os slides 13 e 14 |

Quase todos os commits ficaram na conta do Vitor, por onde passaram as mudanças feitas com apoio da IA. Desde 04/12, essa foi a conta usada no repositório.

Marcos pactuados:

- Iteração 1 · Planejamento (qua 02/12): sistema rodando a partir do README (publicar na nuvem ficou fora do escopo), com a `v1.0.0`, as 22 issues e o PR 0 com pipeline. O PR 0 entrou na `main` em 03/12, um dia depois.
- Iteração 2 · Construção (sex 04/12): F1, F2 e F3 em PRs com o pipeline verde e a tag `v2.0.0-rc1`. Saiu no dia.
- Iteração 3 · Entrega (sáb 05/12): teste de retomada e tag `v2.0.0`. Saiu em 04/12, com o teste rodado com o Claude. A parte com outra equipe ficou pendente.
- Defesa final (seg 07/12): os quatro, com slides, demonstração e arguição individual.

Como a equipe trabalha:

- O combinado era ter uma conversa curta por dia sobre o que cada um fez, o que ia fazer e onde travou. As reuniões ficaram sem registro. Em 04/12, o quadro e o status foram montados de uma vez, com apoio da IA e a partir do histórico do GitHub. O limite é de 2 itens em "Fazendo" e 2 em "Em revisão".
- Se alguém quiser achar uma decisão depois, a gente deixou um lugar para cada tipo. As escolhas de arquitetura estão nos ADRs, as mudanças de escopo e de processo estão no A10, as mudanças de código ficam nos PRs com os testes verdes e as lições estão no A12.
- Como atrasos e riscos são tratados: cada risco do A07 tem dono e indicador. Atraso no caminho crítico usa a reserva de horas do A05; quando ela acaba, corta-se escopo, nunca a data. Exemplo real: em 04/12 os PRs ficaram parados esperando aprovação, o grupo passou a juntar tudo por uma conta só e os merges saíram no mesmo dia.

Ainda falta: uma evidência que já exista da contribuição do Felipe (hoje a coluna aponta só a apresentação e os documentos de gestão).
