# Ficha 9 · Acordo de equipe e plano de iterações

**Ficha 9 de 10** · Tema: acordo de equipe e iterações · Responsável: Felipe · Situação em 05/12/2026

*Responsabilidades, marcos e defesa individual das escolhas.*

A entrega é coletiva, mas na defesa cada integrante responde por qualquer parte do projeto. A matriz RACI completa está no [A06](../06-gerenciamento-do-projeto/A06-raci.md).

| Integrante | Responsabilidade principal | Responsabilidade de apoio | Evidência de contribuição |
| --- | --- | --- | --- |
| Felipe | Gerente do projeto: Kit A01 a A12, quadro, riscos, status e envio no AVA | Par do Gabriel nos requisitos | Defesa da gestão (slides de abertura, planejamento e acompanhamento, lições e aceite) e envio no AVA (o envio passou para o Vitor em 05/12, M11). Os documentos de gestão foram redigidos com a ferramenta de IA a partir do plano do grupo ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M05). |
| Gabriel | Processo, requisitos e projeto: BPMN, histórias, MoSCoW, UML e rastreabilidade | Par do Felipe; organização do teste de retomada com outra equipe | Merges dos PRs #30, #31, #32 e #34 pela conta dele, em 04/12, entre 15h38 e 15h40 (sem aprovação, lição L1); defesa dos slides de processo, requisitos e projeto. O teste de retomada não foi feito com outra equipe: foi feito pela ferramenta de IA, a pedido do Vitor ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M08). |
| Matheus | Desenvolvimento da evolução: F1, F2, F3, camadas e ADRs | Par do Vitor | Aprovação e merge do PR 0 (#23), em 03/12; demonstração e slides de telas, arquitetura e ADRs. |
| Vitor | Qualidade, ambiente e release: pipeline, testes, issues, tags e roteiro de retomada | Par do Matheus | Diagnóstico do D01 no Ciclo 1 (03/11); execução das mudanças com a ferramenta de IA, pela conta dele ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M03 e M06); merges e tag `v2.0.0-rc1` (04/12); slides de testes, release e sustentação. |

Os commits de código estão na conta do Vitor, porque o grupo decidiu executar as mudanças com a ferramenta de IA (M03), e desde 04/12 só essa conta mexe no repositório (M06). As exceções são os merges citados acima, do Gabriel e do Matheus. A contribuição de cada um fica na apresentação e na arguição.

> **Falta:** evidência que já exista da contribuição do Felipe. Ele não tem atividade registrada no GitHub, e a coluna aponta só a apresentação, que ainda vai acontecer. Se o grupo não tiver outra evidência, a coluna fica como está e a contribuição é provada na arguição.

| Marco | Objetivo da apresentação | Entrega mínima | Data pactuada |
| --- | --- | --- | --- |
| Iteração 1 · Planejamento | Sistema implantado e acessível (no nosso caso, rodando a partir do README; publicar na nuvem ficou fora do escopo, [A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md)) | Release documentada e rastreável: linha de base `v1.0.0`, 22 issues e PR 0 com pipeline (#23) | qua 02/12. O PR 0 entrou na `main` em 03/12, um dia depois. |
| Iteração 2 · Construção | Evolução entregue e testada | Mudança de requisito com suíte verde: F1, F2 e F3 em PRs com o pipeline verde (#28 a #33) e a tag `v2.0.0-rc1` | sex 04/12. Os PRs foram abertos no dia, e tudo entrou na `main` no fim da tarde, com a tag. |
| Iteração 3 · Entrega | Sustentação e handover | Outra equipe consegue retomar o sistema: teste de retomada e tag `v2.0.0` | sáb 05/12. Feito em 04/12, pela ferramenta de IA num clone novo, e não por outra equipe (M08). |
| Defesa final | Os três ciclos em 15 minutos, com os quatro integrantes | Slides, demonstração e arguição individual | seg 07/12 |

**Ritual de acompanhamento da equipe:** o combinado no plano ([A08](../06-gerenciamento-do-projeto/A08-comunicacao.md)) era uma reunião curta por dia, de 15 minutos (o que fiz, o que vou fazer, o que me trava), e depois dela o Felipe atualizaria o quadro, o status (A09) e os riscos (A07). Na prática, as reuniões não deixaram registro, e o quadro e o A09 foram preenchidos de uma vez em 04/12, com a ferramenta de IA, a partir do histórico do GitHub ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M05). O limite de WIP do quadro é de 2 itens em "Fazendo" e 2 em "Em revisão", como no modelo do Kit.

**Como as decisões serão registradas:** decisões de arquitetura em ADRs ([pasta dos ADRs](../07-sustentacao-e-encerramento/02-adrs/) e [Ficha 6](ficha-06-registro-de-decisao-adr.md)); mudanças de escopo ou de processo no [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md); cada mudança de código num pull request, com descrição e o pipeline verde antes do merge (M06); lições no [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md). A ideia era registrar no dia, mas a L1, de 03/12, só entrou no A12 em 04/12, junto com o resto do Kit.

**Como atrasos e riscos serão tratados:** cada risco do [A07](../06-gerenciamento-do-projeto/A07-riscos.md) tem dono e indicador. Quando um indicador dispara, o dono avisa no chat do grupo no mesmo dia. Um atraso no caminho crítico consome a reserva do A05 (38% sobre a estimativa); quando ela acaba, corta-se escopo pela linha de corte, nunca a data (R1). Exemplo real: em 04/12 os PRs ficaram esperando aprovação (risco R10); o grupo trocou o processo (M06), e os merges saíram no mesmo dia.

Referência: SOMMERVILLE (2018), cap. 22 — Gerenciamento de projetos; cap. 23 — Planejamento de projeto.
