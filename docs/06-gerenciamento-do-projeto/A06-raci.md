# A06 · Responsabilidades e matriz RACI

Quem responde por quê. A primeira tabela mostra a frente de cada integrante; a segunda é a matriz RACI, entrega por entrega.

## Papéis

| Integrante | Papel | Responde por | Fichas | Par de apoio |
| --- | --- | --- | --- | --- |
| Felipe | Gerente do projeto | Kit A01 a A12, quadro, cronograma, riscos, status e burndown, slides de abertura e fechamento | 1, 2, 9 e 10 | Gabriel |
| Gabriel | Processo, requisitos e projeto | BPMN, histórias e MoSCoW, rastreabilidade, UML, modelo de dados, protótipo e teste de retomada | 3, 5 e 7 | Felipe |
| Matheus | Desenvolvimento da evolução | F1, F2 e F3, camada de serviço, correção dos defeitos, ADRs e demonstração | 6 | Vitor |
| Vitor | Qualidade, ambiente e release | Ambiente reproduzível, pipeline, testes e cobertura, issues, release e roteiro de retomada | 4 e 8 | Matheus |

## Matriz RACI

**Como ler:** R executa; A responde pela entrega (um único A por linha); C é consultado antes; I é informado depois. Todas as linhas abaixo têm um só A, como o Kit pede.

| Entrega | Felipe | Gabriel | Matheus | Vitor | Professor |
| --- | --- | --- | --- | --- | --- |
| Plano do projeto (A01 a A12) | A/R | C | C | C | I |
| Quadro Kanban e status diário | A/R | R | R | R | I |
| BPMN, histórias e backlog | C | A/R | C | I | I |
| UML, modelo de dados e protótipo | I | A/R | C | I | I |
| F1, F2 e F3 | I | C | A/R | C | I |
| ADRs | I | C | A/R | C | I |
| Ambiente, pipeline e testes | I | I | R | A/R | I |
| Issues de defeitos e correções | I | I | R | A/R | I |
| Release v2.0.0 e roteiro de retomada | C | R | C | A/R | I |
| Fichas 1 a 10 | A/R | R | R | R | I |
| Apresentação e ensaio | A/R | R | R | R | I |
| Aceite final (A11) | R | I | I | I | A |

## Comunicação no grupo

Com 4 pessoas são 12 vias de comunicação, pela fórmula n × (n − 1) (Sommerville, 2018, p. 627). Pela regra do Kit, é um tamanho de grupo adequado (até 6). Mesmo assim, para não espalhar a conversa, o plano prevê um quadro só e uma reunião curta por dia ([A08](A08-comunicacao.md)).

## Quem executou no GitHub

Desde 03/12, a execução no GitHub é feita com a ferramenta de IA, pela conta do Vitor ([A10](A10-registro-de-mudancas.md), M03, M05 e M06). A RACI continua valendo para dizer quem responde por cada entrega na defesa.
