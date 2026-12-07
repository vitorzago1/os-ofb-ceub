# A06 · Responsabilidades e matriz RACI

A RACI ajuda a saber com quem falar quando surge uma dúvida ou quando uma entrega trava. Ela mostra quem responde por cada resultado, quem participa do trabalho, quem precisa ser consultado e quem fica informado.

Como ler: A é quem responde pelo resultado daquela parte (só um A por linha); R acompanha junto; C é consultado antes; I é informado depois.

| Entrega | Felipe | Gabriel | Matheus | Vitor |
| --- | --- | --- | --- | --- |
| Plano e gestão (A01 a A12 e quadro) | A/R | C | C | C |
| Processo, histórias e backlog | C | A/R | C | I |
| UML, modelo de dados e protótipo | I | A/R | C | I |
| F1, F2, F3 e demonstração | I | C | A/R | C |
| Arquitetura e ADRs | I | C | A/R | C |
| Testes, pipeline e defeitos | I | I | R | A/R |
| Git, release e roteiro de retomada | C | R | C | A/R |
| Apresentação e Fichas | A/R | R | R | R |

O professor fica como informado em todas as linhas e é quem dá o aceite final, no [termo de aceite](A11-termo-de-aceite.md).

Com 4 pessoas, são 12 vias se a gente contar os dois sentidos de cada conversa, pela fórmula n × (n − 1) (SOMMERVILLE, 2018), que é a mesma da planilha do Kit. Contando só os pares, são 6 canais, pela fórmula n × (n − 1) ÷ 2. É um tamanho de grupo que funciona, mas mesmo assim o plano previa um quadro só e uma reunião curta por dia, como está no [plano de comunicação](A08-comunicacao.md).
