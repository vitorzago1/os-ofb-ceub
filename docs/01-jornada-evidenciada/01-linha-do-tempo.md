# Linha do tempo da jornada (Ficha 1)

O caminho do problema até o sistema funcionando, em duas partes: o Ciclo 1, nas aulas, e o Ciclo 2, que é o Projeto Integrador (01/12 a 07/12). Para cada etapa há a data, o que foi feito, uma evidência que dá para abrir e conferir, e o que essa etapa gerou na seguinte.

As datas e os horários do Ciclo 2 vêm do Git e do GitHub (commits, pull requests, issues, tags e execuções do pipeline), no horário de Brasília. A Ficha 1 no modelo do professor, com as três perguntas respondidas, está em [ficha-01-jornada-do-ciclo-1.md](../09-fichas-do-caderno/ficha-01-jornada-do-ciclo-1.md). A ligação de cada regra com o código e os testes está na [matriz de rastreabilidade](02-matriz-de-rastreabilidade.md) (Ficha 3).

## Resumo

```mermaid
flowchart LR
    C1["Ciclo 1<br/>27/07 a 03/11"] --> D01["03/11<br/>defeito do scrypt"]
    D01 --> BASE["01/12<br/>v1.0.0 e 22 issues"]
    BASE --> P0["03/12<br/>PR 0 na main"]
    P0 --> HIST["04/12<br/>histórias F1, F2 e F3"]
    HIST --> PRS["04/12<br/>PRs 28 a 33"]
    PRS --> RC["04/12<br/>tag v2.0.0-rc1"]
    RC --> RET["04/12<br/>teste de retomada"]
    RET --> V2["04/12<br/>tag v2.0.0"]
    V2 --> ENS["06/12<br/>ensaio, planejado"]
    ENS --> DEF["07/12<br/>defesa, planejada"]
    classDef planejado fill:#fff,stroke:#9ca3af,stroke-dasharray:5 3
    class ENS,DEF planejado
```

As caixas tracejadas ainda não aconteceram.

## Ciclo 1: as aulas (27/07 a 03/11)

O Ciclo 1 foi feito em sala e no AVA, sobre o OS/OFB do professor. Esse sistema é a linha de base `v1.0.0` deste repositório. As datas são as das entregas no AVA, com a data verdadeira; o que foi trabalhado só em sala aparece como "em sala".

| Unidade e conceito | Data | O que foi feito e onde está | O que gerou no Ciclo 2 |
| --- | --- | --- | --- |
| U1 · Visão geral: atributos de qualidade do software (Sommerville, cap. 1) | 27/07 | Expectativas e ideias de projeto, entregues no AVA (Vitor). A `v1.0.0` já guardava a senha com hash e limitava cada passo da esteira a um papel. | O atributo que o sistema promete: uma trilha de fiscalização confiável, sem ordem acima do saldo do contrato. Virou a F1 (RN-01 a RN-03) e o [ADR-003](../07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md). |
| U2 · Modelos de processo: dirigidos a plano e ágeis (Sommerville, cap. 2 e 3) | 03/08 | Resenha do Manifesto Ágil e dos modelos de processo, no AVA (Vitor). | A abordagem híbrida do PI: marcos fixos e Kanban no dia a dia ([modelo de desenvolvimento](../02-processo-e-requisitos/05-modelo-de-desenvolvimento.md)). |
| U3 · Requisitos: engenharia de requisitos e priorização (Sommerville, cap. 4) | 02/09 | BPMN e board de requisitos, no AVA (Vitor). | O [BPMN antes e depois](../02-processo-e-requisitos/01-processo-bpmn.md), as [histórias](../02-processo-e-requisitos/03-historias-de-usuario.md) das issues #25 a #27 e o [backlog MoSCoW](../02-processo-e-requisitos/04-backlog-moscow.md). |
| U4 · Projeto do sistema: modelagem e arquitetura em camadas (Sommerville, cap. 5 e 6) | em sala | Estudo da arquitetura do OS/OFB. Na `v1.0.0`, `models.py`, `forms.py` e as rotas do `app.py` são separados, mas as regras da esteira ficavam dentro das rotas. | Regras fora das rotas, em `workflow.py` e `services.py` (PR #28), registradas nos [ADR-001 a ADR-003](../07-sustentacao-e-encerramento/02-adrs/). |
| U5 · Implementação: ambiente, controle de versão e código (Sommerville, cap. 7) | 03/11 | OS/OFB rodando no Mac, com o defeito do `scrypt` diagnosticado e corrigido na máquina do Vitor; relatório no AVA. | O defeito D01 (issue #1) e o ambiente reproduzível do PR 0 (#23): Python 3.12, versões fixadas e `.env`. |
| U6 · Teste do sistema: testes de desenvolvimento e de release (Sommerville, cap. 8) | 03/11 | Os 3 testes da `v1.0.0` (`tests/test_app.py`: página de login, redirecionamento e login com painel) passando depois da correção (Vitor). | Um teste por regra e por defeito, no pipeline a cada push na `main` e a cada pull request: hoje 95 testes e 93% de cobertura ([resultados dos testes](../05-qualidade-e-testes/03-testes-automatizados-e-resultados.md)). |
| U7 · Gestão: implantar, manter e gerir (Sommerville, cap. 9, 22, 23 e 25, no referencial do Caderno) | não registrada | O modelo da Ficha 1 do professor só pede U1 a U6, e a ficha do grupo não registra uma entrega da U7. | O Kit de Artefatos da Aula 10, preenchido no Ciclo 2 ([A01 a A12](../06-gerenciamento-do-projeto/README.md)). |

> **Falta:** a data da aula da U4 e a atividade ou entrega da U7 (gestão) no Ciclo 1, com data, se existir.

> **Falta:** as entregas do Ciclo 1 de Felipe, Gabriel e Matheus no AVA, com data. Elas não foram levantadas a tempo, porque a Ficha 1 foi fechada pelo Vitor, que só vê as próprias entregas ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M07).

**A ponte entre os dois ciclos** é o defeito do `scrypt`: achado em 03/11, ele virou a issue D01 ([#1][i1]) em 01/12, foi corrigido pelo PR 0 ([#23][pr23]) em 03/12, e desde então todo PR roda a suíte de testes no GitHub Actions.

## Ciclo 2: o Projeto Integrador (01/12 a 07/12)

| Data e hora | Etapa | O que foi feito | Evidência | O que gerou |
| --- | --- | --- | --- | --- |
| 01/12, 13h24 | Linha de base | O código OS_OFB_CEUB do professor entra no repositório, sem mudanças, com a tag `v1.0.0`. | commit `94578b0`, tag [`v1.0.0`][v100], [CHANGELOG](../../CHANGELOG.md) | Uma base fixa: todo defeito e toda melhoria são medidos a partir dela. |
| 01/12 | Proposta | O grupo define o tema "Saldo, prazos e pendências", as regras RN-01 a RN-05 e as prioridades. O plano (Termo de Abertura, EAP, estimativas, cronograma, RACI e riscos) fica como rascunho no documento da proposta. | [A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md), linha de base de 01/12; o Kit só entrou no repositório em 04/12 ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M05) | As histórias, o backlog MoSCoW e o Kit A01 a A12. |
| 01/12, 13h27 a 13h28 | Defeitos registrados | Os 22 defeitos levantados na análise do código-base, feita com a ferramenta de IA, viram as issues #1 a #22, com rótulos de severidade, prioridade e módulo. Os marcos It1, It2 e It3 são criados no GitHub. | [issues de defeito][bugs], [marcos][marcos] | A priorização dos defeitos (D01 a D08 como Must) e o PR 0. |
| 01/12, 13h30 | PR 0 aberto | PR #23: código formatado, testes isolados num banco em memória, ambiente fixado em Python 3.12 e pipeline no GitHub Actions, já verde no mesmo dia. | [PR #23][pr23] | A espera pela revisão de outro integrante. |
| 02/12 | Marco It1 · Planejamento | Nada entra na `main`: o PR 0 espera revisão. Felipe e Matheus entram no repositório à noite. | [A09](../06-gerenciamento-do-projeto/A09-status-e-burndown.md), "Status por dia" (IDP 0,00) | O atraso aparece no burndown, e o indicador do risco R1 dispara. |
| 03/12, 09h35 | PR 0 na `main` | Gabriel entra no repositório. O PR #23 entra na `main`, com o merge antes da aprovação (lição L1), e fecha as issues D01, D02 e D07. | [PR #23][pr23]; issues [#1][i1], [#2][i2] e [#7][i7]; [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md), L1 | Ambiente que qualquer pessoa reproduz e pipeline em todo PR: a base da construção. |
| 03/12, 09h58 | Mudança no processo | O grupo pede um fluxo de Git mais simples (M02, PR #24) e decide que as mudanças passam a ser feitas com a ferramenta de IA (Claude Code), pela conta do GitHub do Vitor (M03). | [PR #24][pr24]; [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M02 e M03; [README](../../README.md), seção "Uso de inteligência artificial" | Os PRs da construção, todos abertos pela conta do Vitor. |
| 04/12, 07h58 | Histórias | As histórias F1, F2 e F3 viram as issues #25 a #27, com regras e critérios de aceitação no formato Dado, Quando, Então. Estavam planejadas para 02/12 (A04, atividade D). | issues [#25][i25], [#26][i26] e [#27][i27]; [histórias de usuário](../02-processo-e-requisitos/03-historias-de-usuario.md) | Um PR por história: #29, #30 e #31. |
| 04/12, 08h01 a 08h57 | Construção em PRs | Seis PRs em pilha, cada um sobre o anterior: #28 (testes de caracterização e regras em camadas), #29 (F1 e D04, D05, D06, D13), #30 (F2 e D08 em parte), #31 (F3, dados da demonstração e D18), #32 (defeitos de tela e `/health`) e #33 (documentação: BPMN, UML, ADRs, rastreabilidade, retomada e fichas). Três ficaram vermelhos só por formatação e depois passaram. | PRs [#28][pr28], [#29][pr29], [#30][pr30], [#31][pr31], [#32][pr32] e [#33][pr33]; [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md), L2, L4 e L5; [matriz](02-matriz-de-rastreabilidade.md) | A revisão e o merge na `main`. |
| 04/12, 15h34 a 15h40 | Merges sem aprovação | O PR #34 (Kit A01 a A12 e Fichas 1, 2, 9 e 10) é aberto. Entre 15h38 e 15h40, os PRs #30 a #34 são juntados sem aprovação, nas branches da pilha e fora de ordem (L1 de novo). | [PR #34][pr34]; [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md), L1; risco R10 no [A07](../06-gerenciamento-do-projeto/A07-riscos.md) | A mudança M06: só a conta do Vitor, e merge só com o pipeline verde. |
| 04/12, 17h16 a 17h28 | Tudo na `main` e `v2.0.0-rc1` | O Vitor junta na `main` os PRs #24, #28 e #29 (este já traz F2, F3 e os defeitos de tela) e o #35, com a documentação dos PRs #33 e #34. Fecham as issues #25 (F1), D03, D04, D05, D06 e D13. Sai a tag `v2.0.0-rc1`. | PRs [#29][pr29] e [#35][pr35]; [release v2.0.0-rc1][rc1]; [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M06 e M07 | O teste de retomada sobre a rc1. |
| 04/12, 17h51 a 17h55 | Teste de retomada | A ferramenta de IA, num clone novo e com o cache do pip vazio, sobe a `v2.0.0-rc1` seguindo só o README: 14 segundos até o `/health` responder, e os 95 testes passando, com 93% de cobertura. O teste foi feito pela ferramenta, e não por outra equipe (M08). | [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md), seção 9; [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M08 | A tag `v2.0.0` e um aviso novo no README: esperar o `Running on` antes de abrir o navegador. |
| 04/12, 17h58 | Release `v2.0.0` | O PR #36 registra o teste de retomada e as notas da versão. Sai a tag `v2.0.0`, com o mesmo código da rc1. | [PR #36][pr36]; [release v2.0.0][v200]; [CHANGELOG](../../CHANGELOG.md) | A preparação da entrega: slides, ensaio e defesa. |
| 04/12, 19h51 | Repositório público | O PR #37 atualiza a Ficha 10: o repositório deixou de ser privado. | [PR #37][pr37] | Qualquer pessoa abre as evidências pelo link do repositório. |
| 04/12, 22h46 | Vídeo fora do plano | O PR #38 registra que o vídeo de reserva da demonstração saiu do plano (M09). A contingência passa a ser o slide de Plano B, com 7 capturas, e o sistema no notebook da apresentação. | [PR #38][pr38]; [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M09; risco R2 no [A07](../06-gerenciamento-do-projeto/A07-riscos.md) | O sábado (05/12) fica só com o acerto da documentação: o resto do que estava planejado para ele já tinha sido feito em 04/12. |
| 04/12, 23h34 | Entrega organizada | A pasta `docs/` é separada pelos oito critérios do PI, em pastas numeradas, e os textos são revisados. O texto dos slides entra no repositório. | [PR #39][pr39]; [CHANGELOG](../../CHANGELOG.md), seção "Não lançado" | O envio no AVA. |
| 04/12, 23h43 | Issues fechadas | O PR #40 registra que as issues já corrigidas, que tinham ficado abertas porque os PRs da pilha não entraram direto na `main` (L1), foram fechadas à mão às 23h38. | [PR #40][pr40]; [quadro Kanban](../06-gerenciamento-do-projeto/quadro-kanban.md), "Quadro e GitHub: o que não bate" | No GitHub ficam abertas só as 8 issues adiadas (o D08, em parte, e os defeitos deixados para depois). |
| 05/12, 00h23 | Pendências resolvidas | O PR #41 resolve o que não dependia do grupo: motivo dos defeitos adiados, referências, evidência do Gabriel na Ficha 9 e cards dos PRs #37 a #40 no quadro. | [PR #41][pr41]; [checklist final](../10-checklist-final.md), "Pendências" | A lista do que só o grupo pode dar. |
| 05/12, 00h56 | Slides em PDF | O PR #42 guarda os slides da apresentação em PDF no repositório. | [PR #42][pr42]; [01-slides.pdf](../08-apresentacao-e-defesa/01-slides.pdf) | O pacote do AVA e o ensaio. |
| 05/12, à noite | Revisão final | O PR #43 junta a revisão final: slides refeitos (27 páginas), BPMN redesenhado, números conferidos até o PR #42, o pré-teste da demonstração no navegador e as mudanças M10 (sem contato com o professor; plano para a data do sorteio) e M11 (ensaio individual e envio pela conta do Vitor). | [PR #43][pr43]; [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M10 e M11 | A entrega no AVA e a defesa. |
| 06/12 (planejado) | Ensaio e envio | Cada integrante ensaia a própria fala sozinho (M11), e o Vitor envia no AVA. O AVA fecha em 07/12, às 23h59. | [A04](../06-gerenciamento-do-projeto/A04-cronograma.md), atividades R e S | A defesa. |
| 07/12 (planejado) | Defesa final | Apresentação com os quatro integrantes, arguição individual e pedido de aceite ao professor. Se o professor pedir para seguir o sorteio de 10/11, o Felipe, o Gabriel e o Matheus apresentam em 14/12 (M10). | [A04](../06-gerenciamento-do-projeto/A04-cronograma.md), atividade T; [A11](../06-gerenciamento-do-projeto/A11-termo-de-aceite.md) | O encerramento do Ciclo 2. |

## Planejado contra feito

O plano tinha três marcos no GitHub: It1 · Planejamento (02/12), It2 · Construção (04/12) e It3 · Entrega (05/12). O que aconteceu de verdade está no [A09](../06-gerenciamento-do-projeto/A09-status-e-burndown.md), com o burndown:

- **It1:** o PR 0 entrou na `main` em 03/12, um dia depois do marco, porque esperava revisão.
- **It2:** a construção inteira (F1, F2, F3, defeitos e documentação) entrou na `main` em 04/12, no dia do marco, com a tag `v2.0.0-rc1`.
- **It3:** adiantada para 04/12: o teste de retomada, feito pela ferramenta (M08), e a tag `v2.0.0`. O vídeo de reserva saiu do plano (M09).
- **Burndown em 04/12:** 8,3 h restantes, abaixo da linha ideal (23,5 h), e IDP 1,15.

## Como conferir

Qualquer pessoa pode refazer esta linha do tempo a partir do repositório:

```bash
git log --oneline main      # commits e merges, do mais novo ao mais antigo
git tag                     # v1.0.0, v2.0.0-rc1 e v2.0.0
gh pr list --state all      # os pull requests, com data e situação
gh issue list --state all   # os defeitos D01 a D22 e as histórias F1 a F3
```

As execuções do pipeline estão na aba [Actions][actions] do GitHub.

Referência: SOMMERVILLE (2018), cap. 1 a 8; PRESSMAN e MAXIM (2021), partes de processo, modelagem e qualidade.

[v100]: https://github.com/vitorzago1/os-ofb-ceub/tree/v1.0.0
[rc1]: https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0-rc1
[v200]: https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0
[bugs]: https://github.com/vitorzago1/os-ofb-ceub/issues?q=is%3Aissue+label%3Abug
[marcos]: https://github.com/vitorzago1/os-ofb-ceub/milestones?state=all
[actions]: https://github.com/vitorzago1/os-ofb-ceub/actions
[i1]: https://github.com/vitorzago1/os-ofb-ceub/issues/1
[i2]: https://github.com/vitorzago1/os-ofb-ceub/issues/2
[i7]: https://github.com/vitorzago1/os-ofb-ceub/issues/7
[i25]: https://github.com/vitorzago1/os-ofb-ceub/issues/25
[i26]: https://github.com/vitorzago1/os-ofb-ceub/issues/26
[i27]: https://github.com/vitorzago1/os-ofb-ceub/issues/27
[pr23]: https://github.com/vitorzago1/os-ofb-ceub/pull/23
[pr24]: https://github.com/vitorzago1/os-ofb-ceub/pull/24
[pr28]: https://github.com/vitorzago1/os-ofb-ceub/pull/28
[pr29]: https://github.com/vitorzago1/os-ofb-ceub/pull/29
[pr30]: https://github.com/vitorzago1/os-ofb-ceub/pull/30
[pr31]: https://github.com/vitorzago1/os-ofb-ceub/pull/31
[pr32]: https://github.com/vitorzago1/os-ofb-ceub/pull/32
[pr33]: https://github.com/vitorzago1/os-ofb-ceub/pull/33
[pr34]: https://github.com/vitorzago1/os-ofb-ceub/pull/34
[pr35]: https://github.com/vitorzago1/os-ofb-ceub/pull/35
[pr36]: https://github.com/vitorzago1/os-ofb-ceub/pull/36
[pr37]: https://github.com/vitorzago1/os-ofb-ceub/pull/37
[pr38]: https://github.com/vitorzago1/os-ofb-ceub/pull/38
[pr39]: https://github.com/vitorzago1/os-ofb-ceub/pull/39
[pr40]: https://github.com/vitorzago1/os-ofb-ceub/pull/40
[pr41]: https://github.com/vitorzago1/os-ofb-ceub/pull/41
[pr42]: https://github.com/vitorzago1/os-ofb-ceub/pull/42
[pr43]: https://github.com/vitorzago1/os-ofb-ceub/pull/43
