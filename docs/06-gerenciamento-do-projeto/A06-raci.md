# A06 · Responsabilidades e matriz RACI

A RACI mostra quem responde por cada parte do trabalho. O grupo definiu o tema, as regras e as prioridades, e o Claude, conduzido pelo Vitor, escreveu o código, os testes e a primeira versão dos documentos. Por isso a tabela mostra quem acompanha cada parte e pode responder por ela, e não quem escreveu.

Como ler: A é quem responde pela parte e defende ela na apresentação (só um A por linha); R acompanha junto; C é consultado antes; I é informado depois.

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

Cada um tem um par de apoio para estudar a parte do outro: Felipe com Gabriel, e Matheus com Vitor. Na apresentação, cada um fala da parte em que é A, como está na [divisão das falas](../08-apresentacao-e-defesa/02-roteiro-e-divisao-das-falas.md).

Com 4 pessoas são 12 vias de comunicação, pela conta n × (n − 1) (SOMMERVILLE, 2018), que é a mesma da planilha do Kit. Essa conta separa os dois sentidos: o Felipe falando com o Gabriel é uma via, e o Gabriel falando com o Felipe é outra. Se contar só os pares de pessoas, sem separar o sentido, são 6 canais, pela conta n × (n − 1) ÷ 2. É um tamanho de grupo que funciona, mas mesmo assim o plano previa um quadro só e uma reunião curta por dia, como está no [plano de comunicação](A08-comunicacao.md).
