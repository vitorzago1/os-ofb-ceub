# A03 · Estrutura Analítica do Projeto

Decomposta por entregas, pela regra dos 100%: todo o trabalho do grupo está aqui, e só ele.

| Código | Pacote ou entrega | Descrição | Critério de aceitação | Responsável |
| --- | --- | --- | --- | --- |
| **1** | **Gestão** | Gerenciamento do projeto | Plano em docs/gestao e quadro atualizado | Felipe |
| 1.1 | TAP e plano | A01 a A08 preenchidos no Kit | Revisado pelo grupo até qua 02 | Felipe |
| 1.2 | Status e mudanças | A09 com burndown e A10 | Atualizados a cada dia | Felipe |
| 1.3 | Encerramento | A11, A12 e Ficha 10 | Aceite e lições registrados até sáb 05 | Felipe |
| **2** | **Requisitos e projeto** | Modelos que guiam a evolução | Artefatos em docs/diagramas, ligados às regras RN | Gabriel |
| 2.1 | BPMN | Processo antes e depois da 2.0 | Depois, com o gateway de saldo e o evento de prazo | Gabriel |
| 2.2 | Histórias e MoSCoW | Histórias de F1, F2 e F3 e backlog priorizado (Ficha 7) | Uma issue por história, com critérios Dado/Quando/Então | Gabriel |
| 2.3 | UML, dados e protótipo | Casos de uso, classes, sequência, estados, modelo de dados e telas | Coerentes com F1, F2 e F3 e prontos antes do primeiro PR de feature | Gabriel |
| 2.4 | Rastreabilidade | Ficha 3: regra → código → teste → PR | Toda RN ligada a código e teste | Gabriel |
| **3** | **Evolução** | Funcionalidades da 2.0 | F1, F2 e F3 na main por PR revisado | Matheus |
| 3.1 | Regras em camadas | workflow.py e services.py, com testes de caracterização | Testes de caracterização verdes antes e depois | Matheus |
| 3.2 | F1 Saldo e vigência | RN-01 a RN-03 na emissão de OS/OFB | Critérios de RN-01 a RN-03 passando | Matheus |
| 3.3 | F2 Minhas pendências | RN-04: a fila de cada papel | Teste por papel passando | Matheus |
| 3.4 | F3 Alerta de atraso | RN-05: selo, contador e filtro | Teste com data fixa passando | Matheus |
| 3.5 | Defeitos Must | D01 a D08 | Cada issue fechada por PR com teste | Matheus, com o Vitor |
| **4** | **Qualidade** | Ambiente, testes e pipeline | Pipeline verde na main | Vitor |
| 4.1 | Ambiente reproduzível | Python 3.12, versões fixadas e .env | Sistema sobe do zero com o README | Vitor |
| 4.2 | Pipeline de testes | GitHub Actions | Roda a cada push e PR | Vitor |
| 4.3 | Suíte e cobertura | pytest e pytest-cov | 70% ou mais em app.py e models.py | Vitor |
| 4.4 | Issues de defeitos | D01 a D22 no GitHub | 22 issues com rótulos de severidade, prioridade e módulo | Vitor |
| **5** | **Sustentação** | Handover para outra equipe | Outra pessoa sobe e entende o sistema sem ajuda | Vitor |
| 5.1 | README e retomada | README.md e docs/retomada.md | Seguidos à risca no teste de retomada | Vitor |
| 5.2 | ADRs | ADR-001 a ADR-003 (Ficha 6) | Cada ADR com a alternativa descartada | Matheus |
| 5.3 | Release | Tags v2.0.0-rc1 e v2.0.0, com notas | Tag e notas de versão publicadas | Vitor |
| 5.4 | Teste de retomada | Colega de outra equipe, numa máquina limpa | Resultado registrado no A11 | Gabriel |
| **6** | **Defesa** | Apresentação de 07/12 | 15 minutos, ensaiada | Felipe |
| 6.1 | Slides e roteiro | Slides com notas e colas | Tempos por pessoa fechando 15 minutos | Felipe |
| 6.2 | Ensaio | Banco de perguntas da arguição | Cada um responde às perguntas do banco | Todos |
| 6.3 | Envio no AVA | Entrega final | Enviado até dom 06 | Felipe |

