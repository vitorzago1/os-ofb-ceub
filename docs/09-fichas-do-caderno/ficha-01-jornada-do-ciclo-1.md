# Ficha 1 · A jornada completa do Ciclo 1

Responsável: Felipe. Preenchida em 04/12/2026.

O Ciclo 1 foi feito em sala e no AVA, sobre o OS/OFB do professor, que é a `v1.0.0` do repositório. Os colegas não tinham tempo, então o Vitor fechou a ficha, e a coluna de evidências tem só as entregas dele no AVA. A linha do tempo completa, com o Ciclo 2, está na [linha do tempo](../01-jornada-evidenciada/01-linha-do-tempo.md).

| Unidade | Conceito-chave | Evidência no projeto | Ponto a reforçar |
| --- | --- | --- | --- |
| U1 · Visão geral | atributos de qualidade | expectativas e ideias de projeto (Vitor, 27/07) | dizer o que o sistema promete: trilha confiável, sem ordem acima do saldo (F1) |
| U2 · Modelos de processo | dirigido a plano e ágil | resenha do Manifesto Ágil (Vitor, 03/08) | justificar a abordagem híbrida do PI |
| U3 · Requisitos | requisitos e priorização | BPMN e board de requisitos (Vitor, 02/09) | BPMN antes e depois, histórias #25 a #27 e MoSCoW |
| U4 · Projeto do sistema | modelagem e camadas | estudo da arquitetura do OS/OFB, em sala | tirar as regras das rotas e registrar em ADRs (PR #28) |
| U5 · Implementação | ambiente e versionamento | OS/OFB rodando no Mac, defeito do scrypt achado e corrigido (Vitor, 03/11) | ambiente que qualquer um reproduz (PR #23) |
| U6 · Teste do sistema | testes de desenvolvimento | os 3 testes da `v1.0.0` passando depois da correção (Vitor, 03/11) | um teste por regra e por defeito, rodando no pipeline |

- Principal evolução técnica da equipe no Ciclo 1: sair de "o sistema roda na sala" para "a gente sobe, testa e entende o sistema". O OS/OFB rodou fora da sala, o defeito do scrypt foi achado e explicado e os testes originais passaram.
- Evidência mais forte que a equipe consegue mostrar hoje: o caminho desse defeito. O Vitor achou em 03/11, ele virou a issue #1 em 01/12 e foi fechado pelo PR #23 em 03/12. Desde então todo PR roda os testes no GitHub Actions.
- Maior lacuna a tratar no Ciclo 2: não havia repositório do grupo, pipeline nem plano de gestão, e o sistema não conferia saldo nem vigência ao emitir uma ordem. O Ciclo 2 tratou as duas coisas.

Ainda falta: as entregas do Ciclo 1 de Felipe, Gabriel e Matheus (atividade, data e onde estão no AVA).
