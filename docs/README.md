# Documentação da entrega

Projeto Integrador de Engenharia de Software (CEUB, Prof. Uender Amaral): Release 2.0 "Saldo, prazos e pendências" do OS/OFB. Grupo: Felipe Moura, Gabriel Guimarães, Matheus Santiago e Vitor Zago.

O projeto avançou por etapas, e cada etapa virou um PR. O grupo decidiu o tema, as regras e as prioridades. O uso de IA está declarado no [README](../README.md#uso-de-ia).

## Índice

- Na raiz: [README](../README.md) (o sistema, a instalação e os testes) e [CHANGELOG](../CHANGELOG.md) (o que mudou em cada versão).
- 01 · Jornada evidenciada
  - [Linha do tempo](01-jornada-evidenciada/01-linha-do-tempo.md)
  - [Matriz de rastreabilidade](01-jornada-evidenciada/02-matriz-de-rastreabilidade.md)
- 02 · Processo e requisitos
  - [Processo em BPMN](02-processo-e-requisitos/01-processo-bpmn.md)
  - [Mapa de requisitos](02-processo-e-requisitos/02-mapa-de-requisitos.md)
  - [Histórias de usuário](02-processo-e-requisitos/03-historias-de-usuario.md)
  - [Backlog MoSCoW](02-processo-e-requisitos/04-backlog-moscow.md)
  - [Modelo de desenvolvimento](02-processo-e-requisitos/05-modelo-de-desenvolvimento.md)
- 03 · Projeto do sistema
  - [Arquitetura](03-projeto-do-sistema/01-arquitetura.md)
  - [Modelo de dados](03-projeto-do-sistema/02-modelo-de-dados.md)
  - [Casos de uso](03-projeto-do-sistema/03-uml-casos-de-uso.md), [classes](03-projeto-do-sistema/04-uml-classes.md), [sequência](03-projeto-do-sistema/05-uml-sequencia.md) e [máquina de estados](03-projeto-do-sistema/06-uml-maquina-de-estados.md)
  - [Protótipo de interface](03-projeto-do-sistema/07-prototipo-de-interface.md)
- 04 · Ambiente, implementação e versionamento
  - [Tecnologias](04-ambiente-implementacao-e-versionamento/01-tecnologias.md)
  - [Estrutura do código](04-ambiente-implementacao-e-versionamento/02-estrutura-do-codigo.md)
  - [Git e GitHub](04-ambiente-implementacao-e-versionamento/03-git-e-github.md)
  - [Guia de Git passo a passo](04-ambiente-implementacao-e-versionamento/04-guia-git-passo-a-passo.md)
  - [Prints da instalação e dos testes](04-ambiente-implementacao-e-versionamento/05-prints-da-instalacao-e-testes.md)
- 05 · Qualidade e testes
  - [Plano e casos de teste](05-qualidade-e-testes/01-plano-e-casos-de-teste.md)
  - [Testes automatizados](05-qualidade-e-testes/02-testes-automatizados.md)
  - [Pipeline](05-qualidade-e-testes/03-pipeline.md)
  - [Registro de defeitos](05-qualidade-e-testes/04-registro-de-defeitos.md)
- 06 · Gerenciamento do projeto
  - [A01 Termo de abertura](06-gerenciamento-do-projeto/A01-termo-de-abertura.md), [A02 Partes interessadas](06-gerenciamento-do-projeto/A02-partes-interessadas.md), [A03 EAP](06-gerenciamento-do-projeto/A03-eap.md), [A04 Cronograma](06-gerenciamento-do-projeto/A04-cronograma.md), [A05 Estimativas](06-gerenciamento-do-projeto/A05-estimativas.md), [A06 RACI](06-gerenciamento-do-projeto/A06-raci.md)
  - [A07 Riscos](06-gerenciamento-do-projeto/A07-riscos.md), [A08 Comunicação](06-gerenciamento-do-projeto/A08-comunicacao.md), [A09 Status e burndown](06-gerenciamento-do-projeto/A09-status-e-burndown.md), [A10 Registro de mudanças](06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), [A11 Termo de aceite](06-gerenciamento-do-projeto/A11-termo-de-aceite.md), [A12 Lições aprendidas](06-gerenciamento-do-projeto/A12-licoes-aprendidas.md)
  - [Quadro Kanban](06-gerenciamento-do-projeto/quadro-kanban.md) (também no [GitHub Projects](https://github.com/users/Felipemourafranzo/projects/1)), [burndown](06-gerenciamento-do-projeto/burndown.svg) e a [planilha do Kit](06-gerenciamento-do-projeto/Kit_Artefatos_OS_OFB_2.0.xlsx)
- 07 · Sustentação e encerramento
  - [Roteiro de retomada](07-sustentacao-e-encerramento/01-roteiro-de-retomada.md)
  - [ADR-001](07-sustentacao-e-encerramento/02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md), [ADR-002](07-sustentacao-e-encerramento/02-adrs/ADR-002-regras-numa-camada-de-servico.md) e [ADR-003](07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md)
- 08 · Apresentação e defesa
  - [Slides](08-apresentacao-e-defesa/01-slides.md) (e o [PDF](08-apresentacao-e-defesa/01-slides.pdf))
  - [Roteiro dos slides](08-apresentacao-e-defesa/02-roteiro-e-divisao-das-falas.md)
  - [Demonstração](08-apresentacao-e-defesa/03-demonstracao.md)
  - [Perguntas e respostas](08-apresentacao-e-defesa/04-perguntas-e-respostas.md)
  - [Referências](08-apresentacao-e-defesa/05-referencias.md)
- 09 · Fichas do Caderno
  - [Ficha 1](09-fichas-do-caderno/ficha-01-jornada-do-ciclo-1.md), [Ficha 2](09-fichas-do-caderno/ficha-02-radar-de-dominio.md), [Ficha 3](09-fichas-do-caderno/ficha-03-matriz-de-rastreabilidade.md), [Ficha 4](09-fichas-do-caderno/ficha-04-clinica-de-sustentacao.md), [Ficha 5](09-fichas-do-caderno/ficha-05-leitura-orientada.md)
  - [Ficha 6](09-fichas-do-caderno/ficha-06-registro-de-decisao-adr.md), [Ficha 7](09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md), [Ficha 8](09-fichas-do-caderno/ficha-08-prontidao-para-release.md), [Ficha 9](09-fichas-do-caderno/ficha-09-acordo-de-equipe.md), [Ficha 10](09-fichas-do-caderno/ficha-10-checklist-de-entrega.md)

## O que o professor pede e onde está

| O que o professor pede | Onde está |
| --- | --- |
| 1 · Jornada evidenciada | linha do tempo (Ficha 1) e matriz de rastreabilidade (Ficha 3) |
| 2 · Processo e requisitos | BPMN, histórias com critérios, backlog MoSCoW e modelo de desenvolvimento (pasta 02) |
| 3 · Projeto do sistema | arquitetura, modelo de dados, UML e protótipo (pasta 03); esboço de referência no fim do [protótipo de interface](03-projeto-do-sistema/07-prototipo-de-interface.md) |
| 4 · Ambiente, implementação e versionamento | README da raiz, pasta 04, e os commits, PRs e tags no GitHub |
| 5 · Qualidade e testes | pasta 05, a aba Actions e as issues #1 a #22 |
| 6 · Gerenciamento | A01 a A12, quadro Kanban, burndown e planilha (pasta 06) |
| 7 · Sustentação e encerramento | release `v2.0.0`, CHANGELOG, ADRs, roteiro de retomada, A11 e A12; Fichas 4 e 8 |
| 8 · Apresentação e defesa | pasta 08; Fichas 5 e 6; perguntas sobre as decisões do projeto no fim das [perguntas e respostas](08-apresentacao-e-defesa/04-perguntas-e-respostas.md) |
| Checklist de entrega | Ficha 10 |
