# Referências

Todas as obras citadas nos slides e nos documentos do repositório, no formato ABNT usado no slide 25, e onde cada uma é usada. O enunciado pede que cada um justifique as decisões "citando autor e obra": use esta lista para achar o autor da sua parte.

## Lista no formato ABNT

BRASIL. Lei nº 14.133, de 1º de abril de 2021. Lei de Licitações e Contratos Administrativos. Brasília, DF: Presidência da República, 2021. Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm. Acesso em: 1 dez. 2026.

BRASIL. Ministério da Economia. Secretaria de Governo Digital. Instrução Normativa SGD/ME nº 94, de 23 de dezembro de 2022. *Diário Oficial da União*: seção 1, Brasília, DF, n. 245, p. 114, 29 dez. 2022.

DENNIS, Alan; WIXOM, Barbara Haley; ROTH, Roberta M. *Análise e projeto de sistemas*. 5. ed. Rio de Janeiro: LTC, 2014.

FEATHERS, Michael C. *Working effectively with legacy code*. Upper Saddle River: Prentice Hall, 2004.

HUMBLE, Jez; FARLEY, David. *Continuous delivery*: reliable software releases through build, test, and deployment automation. Upper Saddle River: Addison-Wesley, 2010.

NYGARD, Michael. *Documenting architecture decisions*. Cognitect Blog, 15 nov. 2011.

OBJECT MANAGEMENT GROUP. *Business Process Model and Notation (BPMN)*: version 2.0. Needham: OMG, 2011.

POLO, Rodrigo Cantú. *Validação e teste de software*. 1. ed. Curitiba: Contentus, 2020. E-book.

PRESSMAN, Roger S.; MAXIM, Bruce R. *Engenharia de software*: uma abordagem profissional. 9. ed. Porto Alegre: AMGH, 2021.

PROJECT MANAGEMENT INSTITUTE. *A guide to the project management body of knowledge (PMBOK guide)*. 8. ed. Newtown Square: PMI, 2025.

SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018.

VARGAS, Ricardo Viana. *Gerenciamento de projetos*: estabelecendo diferenciais competitivos. 9. ed. Rio de Janeiro: Brasport, 2018.

VAZQUEZ, Carlos Eduardo; SIMÕES, Guilherme Siqueira. *Engenharia de requisitos*: software orientado ao negócio. 1. ed. Rio de Janeiro: Brasport, 2016.


## Onde cada referência é usada

| Referência | Para quê | Onde aparece |
| --- | --- | --- |
| Humble e Farley (2010) | entrega contínua: o pipeline instala e testa tudo do zero antes de cada release | slides 20 e 25; [Ficha 8](../09-fichas-do-caderno/ficha-08-prontidao-para-release.md) |
| Lei 14.133/2021 | base legal do tema: emitir acima do saldo seria alterar o contrato sem formalizar (arts. 124 e 125); fiscalização (art. 117); recebimentos provisório e definitivo (art. 140); multa de mora por atraso (art. 162) | slides 2, 9, 10 e 25; [processo em BPMN](../02-processo-e-requisitos/01-processo-bpmn.md); [histórias de usuário](../02-processo-e-requisitos/03-historias-de-usuario.md); [perguntas](05-perguntas-e-respostas.md), A1 |
| IN SGD/ME 94/2022 | o que são OS e OFB (art. 2º) e os papéis de um contrato público de TI | slides 2 e 25; [A02](../06-gerenciamento-do-projeto/A02-partes-interessadas.md); [histórias de usuário](../02-processo-e-requisitos/03-historias-de-usuario.md) (art. 2º, V); [perguntas](05-perguntas-e-respostas.md), A2 |
| Dennis, Wixom e Roth (2014) | modelagem: casos de uso, classes, sequência; normalização no modelo de dados | slide 25; [roteiro](02-roteiro-de-apresentacao.md), slides 12 e 13; [ADR-003](../07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md); [arquitetura](../03-projeto-do-sistema/01-arquitetura.md); [casos de uso](../03-projeto-do-sistema/03-uml-casos-de-uso.md); [classes](../03-projeto-do-sistema/04-uml-classes.md); [sequência](../03-projeto-do-sistema/05-uml-sequencia.md); [máquina de estados](../03-projeto-do-sistema/06-uml-maquina-de-estados.md) |
| Feathers (2004) | testes de caracterização antes de mexer em código sem testes | slide 25; [roteiro](02-roteiro-de-apresentacao.md), slides 17 e 23; [ADR-002](../07-sustentacao-e-encerramento/02-adrs/ADR-002-regras-numa-camada-de-servico.md); [plano de testes](../05-qualidade-e-testes/01-plano-de-testes.md); [arquitetura](../03-projeto-do-sistema/01-arquitetura.md); [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md) (L4) |
| Nygard (2011) | formato dos ADRs | slides 18 e 25; [ADR-001](../07-sustentacao-e-encerramento/02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md); [Ficha 6](../09-fichas-do-caderno/ficha-06-registro-de-decisao-adr.md) |
| OMG (2011) | notação BPMN 2.0 | slide 25; [roteiro](02-roteiro-de-apresentacao.md), slides 9 e 10; [processo em BPMN](../02-processo-e-requisitos/01-processo-bpmn.md) |
| Polo (2020) | técnicas de casos de teste: valores-limite, partição de equivalência, tabela de decisão e regressão | slide 25; [roteiro](02-roteiro-de-apresentacao.md), slide 19; [plano de testes](../05-qualidade-e-testes/01-plano-de-testes.md) |
| Pressman e Maxim (2021) | conceitos de projeto: modularidade e separação por interesses; prática profissional | slides 17 e 25; [ADR-002](../07-sustentacao-e-encerramento/02-adrs/ADR-002-regras-numa-camada-de-servico.md); [arquitetura](../03-projeto-do-sistema/01-arquitetura.md); [linha do tempo](../01-jornada-evidenciada/01-linha-do-tempo.md); [Ficha 1](../09-fichas-do-caderno/ficha-01-jornada-do-ciclo-1.md); [Ficha 2](../09-fichas-do-caderno/ficha-02-radar-de-dominio.md) |
| Sommerville (2018) | o livro-texto: requisitos, modelagem, arquitetura, teste, evolução, gestão e configuração | quase todos os slides e documentos; ver a tabela por capítulo abaixo |
| Vargas (2018) | gestão do projeto: Termo de Abertura e EAP (a parte do Felipe, pelo plano de 01/12) | slides 3, 5 e 25; [A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md); [A03](../06-gerenciamento-do-projeto/A03-eap.md) |
| PMI, PMBOK (2025) | encerramento do projeto e áreas de foco do Kit, que fala em "PMBOK 8" | fala do slide 24; [A11](../06-gerenciamento-do-projeto/A11-termo-de-aceite.md) |
| Vazquez e Simões (2016) | histórias de usuário e regras de negócio | slides 11 e 25 |

## Sommerville (2018), por capítulo

| Capítulo, seção ou página | Assunto no projeto | Onde aparece |
| --- | --- | --- |
| cap. 1 | atributos de qualidade (U1) | [linha do tempo](../01-jornada-evidenciada/01-linha-do-tempo.md); [Ficha 1](../09-fichas-do-caderno/ficha-01-jornada-do-ciclo-1.md) |
| cap. 2 e 3 | processos dirigidos a plano e desenvolvimento ágil (U2) | [modelo de desenvolvimento](../02-processo-e-requisitos/05-modelo-de-desenvolvimento.md); linha do tempo; Ficha 1 |
| cap. 4 | engenharia de requisitos: priorização (MoSCoW) e rastreabilidade | slides 11, 14 e 25; [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md); [mapa de requisitos](../02-processo-e-requisitos/02-mapa-de-requisitos.md); [histórias](../02-processo-e-requisitos/03-historias-de-usuario.md); [backlog MoSCoW](../02-processo-e-requisitos/04-backlog-moscow.md); [Ficha 3](../09-fichas-do-caderno/ficha-03-matriz-de-rastreabilidade.md); [Ficha 5](../09-fichas-do-caderno/ficha-05-leitura-orientada.md); [Ficha 7](../09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md) |
| cap. 5 | modelagem de sistemas: BPMN e UML | [processo em BPMN](../02-processo-e-requisitos/01-processo-bpmn.md); diagramas UML da [pasta 03](../03-projeto-do-sistema/); [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md) (L5) |
| cap. 6 | projeto de arquitetura: camadas e decisões de alto impacto | slides 17, 18 e 25; [ADR-001](../07-sustentacao-e-encerramento/02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md), [ADR-002](../07-sustentacao-e-encerramento/02-adrs/ADR-002-regras-numa-camada-de-servico.md) e [ADR-003](../07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md); [arquitetura](../03-projeto-do-sistema/01-arquitetura.md); [Ficha 6](../09-fichas-do-caderno/ficha-06-registro-de-decisao-adr.md) |
| cap. 7 | implementação e ambiente (U5) | linha do tempo; Ficha 1 |
| cap. 8 | teste de software: níveis de teste | slides 19 e 25; [plano de testes](../05-qualidade-e-testes/01-plano-de-testes.md); matriz de rastreabilidade; Ficha 3 |
| cap. 9 | evolução de software | slides 18, 21 e 22; ADR-001; [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md); [backlog MoSCoW](../02-processo-e-requisitos/04-backlog-moscow.md); [Ficha 4](../09-fichas-do-caderno/ficha-04-clinica-de-sustentacao.md), Ficha 6, Ficha 7 e [Ficha 8](../09-fichas-do-caderno/ficha-08-prontidao-para-release.md) |
| cap. 22: p. 610, Fig. 22.3, 22.5 e 22.6 | riscos: classes, tipos, estratégias e indicadores | slide 7; [A07](../06-gerenciamento-do-projeto/A07-riscos.md); [Ficha 9](../09-fichas-do-caderno/ficha-09-acordo-de-equipe.md) |
| p. 607 | critérios de sucesso do projeto | slides 3 e 24; [A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md); [aceite, pendências e lições](../07-sustentacao-e-encerramento/04-aceite-pendencias-e-licoes.md) |
| p. 627 | vias de comunicação, n × (n − 1) | [A06](../06-gerenciamento-do-projeto/A06-raci.md) |
| seção 23.2 | abordagem híbrida: plano para o que é fixo, Kanban no dia a dia | slides 6 e 25; [gestão](../06-gerenciamento-do-projeto/README.md); modelo de desenvolvimento; [Ficha 2](../09-fichas-do-caderno/ficha-02-radar-de-dominio.md) |
| seção 23.2.1 | termo de abertura | A01 |
| seção 23.2.2 | rever o progresso e registrar lições | [A09](../06-gerenciamento-do-projeto/A09-status-e-burndown.md); A12 |
| seção 23.4 | linha de corte do R1: corta escopo, não a data | A07 |
| seção 23.5 e p. 640 | estimativas e reserva de 30% a 50% | slides 5 e 25; [A05](../06-gerenciamento-do-projeto/A05-estimativas.md) |
| p. 641 | marco não é entregável | [A04](../06-gerenciamento-do-projeto/A04-cronograma.md) |
| cap. 22 e 23 | gerenciamento e planejamento de projeto | Ficha 9; linha do tempo (U7) |
| seção 24.4 | pipeline como condição do merge | modelo de desenvolvimento |
| cap. 25 | gerenciamento de configuração: versão, construção, mudanças e release | slides 20 e 25; [documentação da release](../07-sustentacao-e-encerramento/01-documentacao-da-release.md); roteiro de retomada; Ficha 4 e Ficha 8 |
| seção 25.3 | registro de mudanças | [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md) |
| seção 25.4 | encerramento: aceitar, transferir e aprender | [A11](../06-gerenciamento-do-projeto/A11-termo-de-aceite.md); aceite, pendências e lições |

## Sobre os capítulos

O número do capítulo de Dennis, Wixom e Roth (cap. 6, Modelagem de dados, com o diagrama entidade-relacionamento e a normalização) vem do sumário da 5ª edição em inglês (Wiley, 2012), da qual a edição da LTC é a tradução. Vale conferir o número na edição da biblioteca antes de citar.

## Outros materiais citados

- Materiais da disciplina, do Prof. Uender Amaral: o Método de Avaliação do Projeto Integrador (Ciclo 2), o Caderno de Dinâmicas e Modelos de Entrega (v2.0), de onde vêm as Fichas 1 a 10 e o banco de perguntas, e o Kit de Artefatos da Aula 10 (A01 a A12).
- O [CHANGELOG.md](../../CHANGELOG.md) segue o formato Keep a Changelog e o versionamento semântico (SemVer). O repositório não traz referência bibliográfica dessas convenções.
