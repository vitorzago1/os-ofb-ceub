# Ficha 1 · A jornada completa do Ciclo 1

**Ficha 1 de 10** · Tema: mapa da jornada do Ciclo 1 · Responsável: Felipe · Situação em 04/12/2026

*Do problema de engenharia ao sistema testado: reconstrua o percurso com evidências.*

Esta ficha foi fechada pelo Vitor em 04/12, porque os colegas não tinham tempo ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M07). Por isso a coluna "Evidência no projeto" mostra só as entregas do Vitor no AVA.

O Ciclo 1 (Unidades 1 a 6) foi feito em sala e no AVA, sobre o OS/OFB do professor. Esse sistema é a linha de base `v1.0.0` deste repositório. Na coluna "Ponto a reforçar", cada linha diz também onde o ponto foi reforçado no Ciclo 2.

| Unidade | Conceito-chave | Evidência no projeto | Ponto a reforçar |
| --- | --- | --- | --- |
| U1 · Visão geral | Atributos de qualidade do software: confiabilidade, segurança e manutenibilidade (Sommerville, cap. 1) | Expectativas e ideias de projeto, entregues no AVA (Vitor, 27/07). A `v1.0.0` já guardava a senha com hash e limitava cada passo da esteira a um papel. | Dizer qual atributo o OS/OFB promete: uma trilha de fiscalização confiável, sem ordem acima do saldo do contrato. Reforçado na F1 (RN-01 a RN-03) e no [ADR-003](../07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md). |
| U2 · Modelos de processo | Processos dirigidos a plano e desenvolvimento ágil (Sommerville, cap. 2 e 3) | Resenha do Manifesto Ágil e dos modelos de processo, no AVA (Vitor, 03/08) | Justificar o processo do PI: abordagem híbrida, com marcos fixos e Kanban no dia a dia ([gestão](../06-gerenciamento-do-projeto/README.md)). |
| U3 · Requisitos | Engenharia de requisitos e priorização (Sommerville, cap. 4) | BPMN e board de requisitos, no AVA (Vitor, 02/09) | Modelar o processo antes e depois da evolução e escrever histórias com critérios: [BPMN](../02-processo-e-requisitos/01-processo-bpmn.md), issues #25 a #27 e [Ficha 7](ficha-07-escopo-da-evolucao.md). |
| U4 · Projeto do sistema | Modelagem e arquitetura em camadas (Sommerville, cap. 5 e 6) | Estudo da arquitetura do OS/OFB em sala. Na `v1.0.0`, `models.py`, `forms.py` e as rotas do `app.py` já eram separados, mas as regras da esteira ficavam dentro das rotas. | Registrar as decisões e tirar as regras das rotas: [ADR-001 a ADR-003](../07-sustentacao-e-encerramento/02-adrs/), `workflow.py` e `services.py` (PR #28) e [UML](../03-projeto-do-sistema/README.md). |
| U5 · Implementação | Ambiente, controle de versão e implementação (Sommerville, cap. 7) | OS/OFB rodando no Mac, com o defeito do `scrypt` diagnosticado e corrigido na máquina do Vitor; relatório no AVA (Vitor, 03/11) | Ter um ambiente que qualquer pessoa reproduz: Python 3.12, versões fixadas e `.env` (D01 e D07, PR #23), e o fluxo de branch e PR do [guia de Git](../04-ambiente-implementacao-e-versionamento/05-guia-git-passo-a-passo.md). |
| U6 · Teste do sistema | Testes de desenvolvimento e de release (Sommerville, cap. 8) | Os 3 testes da `v1.0.0` (`tests/test_app.py`: página de login, redirecionamento e login com painel) passando depois da correção (Vitor, 03/11) | Um teste para cada regra e para cada defeito, rodando no pipeline a cada push na `main` e a cada pull request: 95 testes e 93% de cobertura ([testes](../05-qualidade-e-testes/03-testes-automatizados-e-resultados.md) e [rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md)). |

> **Falta:** as entregas do Ciclo 1 do Felipe, do Gabriel e do Matheus (atividade, data e onde estão no AVA), para completar a coluna "Evidência no projeto" e a tabela "Entregas do Ciclo 1 de cada integrante", mais abaixo.

**Principal evolução técnica da equipe no Ciclo 1:** sair de "o sistema roda na sala" para "nós subimos, testamos e diagnosticamos o sistema". O OS/OFB rodou fora da sala, um defeito real de ambiente foi encontrado e explicado, e os testes originais passaram.

**Evidência mais forte que a equipe consegue demonstrar hoje:** o caminho do defeito de 03/11 até o pipeline. O defeito virou a issue D01 (#1), que o PR 0 (#23) fechou em 03/12. Desde então, todo PR roda a suíte no GitHub Actions, que hoje tem 95 testes e 93% de cobertura.

**Maior lacuna a ser tratada no Ciclo 2:** no fim do Ciclo 1 não havia repositório do grupo, pipeline nem plano de gestão, e o sistema não conferia saldo nem vigência ao emitir uma ordem. O Ciclo 2 tratou as duas coisas: repositório com issues e PRs, pipeline, [Kit A01 a A12](../06-gerenciamento-do-projeto/README.md) e a F1.

## Linha do tempo

- **27/07 a 03/11 · Ciclo 1:** as Unidades 1 a 6, em sala e no AVA (tabela acima).
- **03/11 · Diagnóstico:** o OS/OFB não sobe no Python 3.9 do macOS (falta o `hashlib.scrypt`). Esse achado virou o defeito D01.
- **01/12 · Começo do Ciclo 2:** repositório com a linha de base `v1.0.0`, os 22 defeitos como issues (#1 a #22) e o PR 0 aberto (#23).
- **03/12 · PR 0 na `main`:** ambiente reproduzível, testes isolados e pipeline; a issue D01 é fechada.
- **04/12 · Construção:** F1, F2, F3, defeitos e documentação em PRs com o pipeline verde (#28 a #34). No fim da tarde, tudo na `main` e a tag `v2.0.0-rc1`. Logo depois, das 17h51 às 17h55, o teste de retomada, feito pela ferramenta de IA e não por outra equipe (M08), e a tag `v2.0.0`.
- **04/12, à noite · Vídeo fora do plano:** o vídeo de reserva da demonstração, planejado para 05/12, saiu do plano ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M09).
- **06/12 · Ensaio (planejado).**
- **07/12 · Defesa.**

## Entregas do Ciclo 1 de cada integrante

Só entram aqui entregas que existem no AVA, com a data verdadeira. O Vitor, que fechou a ficha, só vê as próprias entregas no AVA. As dos outros integrantes estão no AVA de cada um e não foram levantadas a tempo (M07).

| Integrante | Entregas do Ciclo 1 |
| --- | --- |
| Vitor | 27/07 expectativas e ideias de projeto · 03/08 Manifesto Ágil e modelos de processo · 02/09 BPMN e board de requisitos · 03/11 OS/OFB rodando, defeito do `scrypt` e testes |
| Felipe, Gabriel e Matheus | Não levantadas (M07; ver o "Falta" acima). As atividades do Ciclo 1 foram as mesmas para a turma, e o professor vê no AVA as entregas de cada um. |

Referência: SOMMERVILLE (2018), cap. 1 a 8; PRESSMAN e MAXIM (2021), partes de processo, modelagem e qualidade.
