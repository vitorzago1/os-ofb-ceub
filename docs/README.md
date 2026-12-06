# Documentação da entrega

Projeto Integrador de Engenharia de Software (CEUB, Prof. Uender Amaral), Release 2.0 "Saldo, prazos e pendências" do OS_OFB_CEUB. Grupo: Felipe Moura, Gabriel Guimarães, Matheus Santiago e Vitor Zago.

As pastas seguem os oito critérios da rubrica do PI, na mesma ordem do PDF do professor. Cada pasta tem um `README.md` com a lista dos arquivos, e cada documento fica num arquivo próprio.

| Pasta | Critério da rubrica | O que tem |
| --- | --- | --- |
| [01-jornada-evidenciada](01-jornada-evidenciada/README.md) | 1 · Jornada evidenciada | linha do tempo das etapas U1 a U7 e da Release 2.0, matriz de rastreabilidade |
| [02-processo-e-requisitos](02-processo-e-requisitos/README.md) | 2 · Processo e requisitos | processo em BPMN, mapa de requisitos, histórias de usuário com critérios de aceitação, backlog MoSCoW, modelo de desenvolvimento |
| [03-projeto-do-sistema](03-projeto-do-sistema/README.md) | 3 · Projeto do sistema | arquitetura, modelo de dados, quatro diagramas UML, telas do sistema |
| [04-ambiente-implementacao-e-versionamento](04-ambiente-implementacao-e-versionamento/README.md) | 4 · Ambiente, implementação e versionamento | tecnologias, instalação e execução, estrutura do código, Git e GitHub, guia de Git do grupo |
| [05-qualidade-e-testes](05-qualidade-e-testes/README.md) | 5 · Qualidade e testes | plano e casos de teste, resultados, cobertura, pipeline, registro de defeitos |
| [06-gerenciamento-do-projeto](06-gerenciamento-do-projeto/README.md) | 6 · Gerenciamento do Projeto Integrador | Kit A01 a A12 (planilha e texto), burndown, quadro Kanban |
| [07-sustentacao-e-encerramento](07-sustentacao-e-encerramento/README.md) | 7 · Sustentação e encerramento | documentação da release, ADR-001 a ADR-003, roteiro de retomada, aceite, pendências e lições |
| [08-apresentacao-e-defesa](08-apresentacao-e-defesa/README.md) | 8 · Apresentação e defesa | slides em texto, roteiro, divisão das falas, demonstração, perguntas e respostas, referências |
| [09-fichas-do-caderno](09-fichas-do-caderno/README.md) | Caderno de Dinâmicas | Fichas 1 a 10, uma por arquivo |
| [10-checklist-final.md](10-checklist-final.md) | todos | o que está concluído, parcial ou pendente |

Fora da `docs/` ficam o [README](../README.md) do sistema (instalação, uso e uso de IA) e o [CHANGELOG](../CHANGELOG.md), com o que mudou em cada versão.

## Como ler

- A maior parte dos diagramas (arquitetura, UML, modelo de dados, mapa de requisitos, linha do tempo, cronograma e a pilha de PRs) está em Mermaid, dentro dos próprios `.md`, e o GitHub desenha cada um direto na página. O BPMN e o burndown são figuras SVG, que ficam ao lado dos textos.
- Onde falta uma informação que só o grupo pode dar, o texto mostra um aviso **Falta**. Nada foi preenchido com dado inventado.
- Os códigos que aparecem nos textos são os do projeto: F1 a F3 (funcionalidades), RN-01 a RN-05 (regras de negócio), D01 a D22 (defeitos, issues #1 a #22), R1 a R10 (riscos), M01 a M11 (mudanças, no A10) e L1 a L5 (lições, no A12).
- O código, os testes e a documentação foram feitos com a ajuda do Claude Code. Como isso foi feito está na seção "Uso de inteligência artificial" do [README](../README.md).
