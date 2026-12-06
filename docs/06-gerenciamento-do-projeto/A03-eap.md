# A03 · Estrutura Analítica do Projeto (EAP)

A Estrutura Analítica do Projeto, ou EAP, divide a entrega da 2.0 em partes menores. Assim dá para estimar o trabalho e definir quem acompanha cada parte. A regra dos 100%, que o Vargas explica em Gerenciamento de projetos (2018), quer dizer que a divisão cobre todo o trabalho previsto para a entrega.

Os números inteiros são os seis pacotes principais e os números com ponto são as entregas dentro deles. Esta é a versão do plano de 01/12.

| Código | Pacote ou entrega | O que tem | Pronto quando | Responsável |
| --- | --- | --- | --- | --- |
| 1 | Gestão | Plano, quadro, status e encerramento | Plano no repositório e quadro em dia | Felipe |
| 1.1 | Plano | A01 a A08 no Kit | Revisado pelo grupo até 02/12 | Felipe |
| 1.2 | Status e encerramento | A09 a A12, burndown e Ficha 10 | Aceite e lições registrados | Felipe |
| 2 | Requisitos e projeto | Modelos que guiam a 2.0 | No repositório e ligados às regras | Gabriel |
| 2.1 | Processo e histórias | BPMN antes e depois, histórias e MoSCoW | Uma issue por história, com critérios | Gabriel |
| 2.2 | UML, dados e protótipo | Diagramas, modelo de dados e telas | Prontos antes do primeiro PR de código | Gabriel |
| 3 | Evolução | F1, F2, F3 e defeitos obrigatórios | Na main por PR com o pipeline verde | Matheus |
| 3.1 | Arquitetura e camadas | ADRs, testes de caracterização e serviços | Testes verdes antes e depois | Matheus |
| 3.2 | F1, F2 e F3 | Saldo e vigência, pendências e atraso | Critérios passando nos testes | Matheus |
| 4 | Qualidade | Ambiente, testes, pipeline e 22 issues | Pipeline verde e 70% de cobertura | Vitor |
| 5 | Sustentação | README, roteiro de retomada e release | Outra pessoa sobe o sistema só com o README | Vitor |
| 6 | Defesa | Slides, ensaio e envio no AVA | Apresentação de 07/12 ensaiada | Felipe |

"Responsável" aqui é quem acompanha e responde pelo pacote. Quem defende cada parte na apresentação está na [RACI](A06-raci.md).

Depois do plano, três coisas mexeram na EAP, e todas estão no [registro de mudanças](A10-registro-de-mudancas.md):

- o defeito do acesso da contratada ficou só em parte (issue #8 aberta);
- o teste de retomada foi feito pelo Claude em um clone novo, sem a participação de uma pessoa de outra equipe;
- o vídeo de reserva da demonstração saiu do pacote de defesa.

O critério do pacote 2.2 não foi cumprido: os diagramas vieram depois do código, e isso virou uma das [lições aprendidas](A12-licoes-aprendidas.md).
