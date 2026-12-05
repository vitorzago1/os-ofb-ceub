# Aceite, pendências e lições aprendidas

Resumo do encerramento da Release 2.0, em 04/12/2026, à noite. Encerrar é aceitar formalmente, transferir e aprender (Sommerville, 2018, seção 25.4). Os registros completos estão no [A11 · Termo de aceite](../06-gerenciamento-do-projeto/A11-termo-de-aceite.md) e no [A12 · Lições aprendidas](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md).

## 1. Critérios de aceite e situação

Do [A11](../06-gerenciamento-do-projeto/A11-termo-de-aceite.md):

| Item | Evidência | Situação | Responsável |
| --- | --- | --- | --- |
| Critérios de aceitação atendidos | Critérios de F1, F2 e F3 (issues #25 a #27) cobertos pelos testes `test_rn01` a `test_rn05`, verdes no pipeline dos PRs #29 a #31 | Atendido; na `main` desde 04/12 | Felipe |
| Release final publicada | Tag `v2.0.0`, notas de versão e [CHANGELOG.md](../../CHANGELOG.md) ([documentação da release](01-documentacao-da-release.md)) | Atendido em 04/12 | Vitor |
| Arquivos de configuração e instalação | README, `.env.example`, `.python-version` e `requirements.txt` | Atendido (PR #23) | Vitor |
| Handover executado por outra equipe | Registro do teste de retomada ([roteiro de retomada, seção 9](03-roteiro-de-retomada.md#9-teste-de-retomada)) | Em parte: feito em 04/12 pela ferramenta de IA num clone novo, não por outra equipe (M08) | Gabriel |
| Lições aprendidas registradas | A12 com as lições L1 a L5 | Atendido (PR #34, na `main` pelo #35) | Felipe |
| Aceite do patrocinador | Professor Uender Amaral, 07/12/2026, pedido no slide 21 | Pendente: 07/12 | Professor |

### Critério de sucesso do Termo de Abertura

O [A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md) define sucesso como: prazo cumprido, critérios de aceitação de F1, F2 e F3 atendidos, pipeline verde, grupo coeso e aceite do professor (Sommerville, 2018, p. 607).

| Critério | Situação em 04/12 | Evidência |
| --- | --- | --- |
| Prazo cumprido | Atendido: a `v2.0.0` saiu em 04/12; o objetivo era até 06/12 | [página da release](https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0) |
| Critérios de aceitação de F1, F2 e F3 | Atendido | testes `test_rn01` a `test_rn05` ([matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md)) |
| Pipeline verde | Atendido: 95 testes e 93% de cobertura; `app.py` com 90% e `models.py` com 100%, acima da meta de 70% | aba Actions do repositório |
| Grupo coeso | Sem registro próprio no A11 | ver a falta abaixo |
| Aceite do professor | Pendente: pedido na defesa de 07/12 | A11, depois da defesa |

> **Falta:** o A01 lista "grupo coeso" como critério de sucesso, mas o A11 não traz evidência para ele. O grupo precisa dizer como mostra esse critério ou tirá-lo da lista.

## 2. Pendências

### Até a defesa

| Pendência | Quando | Responsável | Onde fica registrado |
| --- | --- | --- | --- |
| Ensaio com o banco de perguntas: cada um explica a sua parte e a de um colega | domingo, 06/12 | Felipe conduz | [perguntas e respostas](../08-apresentacao-e-defesa/05-perguntas-e-respostas.md) |
| Exportar os slides em PDF | até o envio no AVA | Felipe | `docs/08-apresentacao-e-defesa/01-slides.pdf` |
| Envio no AVA: link do repositório, link da release, slides em PDF e Kit de Artefatos | até 07/12, às 23:59 | Felipe | [Ficha 10](../09-fichas-do-caderno/ficha-10-checklist-de-entrega.md) |
| Defesa e pedido de aceite da Release 2.0 | segunda, 07/12 | os quatro; o pedido é no slide 21 | [roteiro da apresentação](../08-apresentacao-e-defesa/02-roteiro-de-apresentacao.md) |
| Registrar a data e a decisão do professor | depois da defesa | Felipe | [A11](../06-gerenciamento-do-projeto/A11-termo-de-aceite.md) |
| Opcional: repetir o teste de retomada com um colega de outra equipe (M08) | se der tempo até a defesa | Gabriel organiza | [roteiro de retomada, seção 9](03-roteiro-de-retomada.md#9-teste-de-retomada) e A11 |

As issues que o CHANGELOG dá como resolvidas na 2.0 e que tinham ficado abertas, #11 (D11), #12 (D12), #14 (D14), #15 (D15), #16 (D16), #18 (D18), #26 (F2) e #27 (F3), foram fechadas à mão em 04/12, às 23:38, cada uma com o PR da correção (ver a [documentação da release](01-documentacao-da-release.md)). Pela RACI do [A06](../06-gerenciamento-do-projeto/A06-raci.md), as issues são do Vitor.

### Para as próximas versões

| Versão | O que fica | Onde está registrado |
| --- | --- | --- |
| 2.1 | Defeitos D09 (limite de login por IP), D10 (auditoria de falhas de login), D17 (clique duplo em "Registrar etapa"), D19 (busca com `%` e acentos), D20 (integridade do Bootstrap) e D22 (chave secreta padrão e senhas de demonstração) | issues abertas; [CHANGELOG.md](../../CHANGELOG.md), "Em aberto"; [Ficha 4](../09-fichas-do-caderno/ficha-04-clinica-de-sustentacao.md) para o D22 |
| 2.1 | Glosa com valor e cancelamento de OS/OFB (Could no MoSCoW) | [Ficha 7](../09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md) |
| 2.1 | Regras da esteira: a fila depois de "Pendência documental" e o prazo próprio para ordem em correção | README, "Limitações conhecidas" |
| 3.0 | D21 (segregação de funções) e o restante do D08 (vínculo da contratada com os contratos dela) | issues #21 e #8; [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M04 |
| 3.0 | Fiscais designados por contrato, anexos, termos em PDF e e-mail (Won't no MoSCoW) | [Ficha 7](../09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md) |
| 3.0 | Troca do SQLite por um banco gerenciado, para uso real | [ADR-001](02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md) e [roteiro de retomada, seção 8](03-roteiro-de-retomada.md#8-riscos-conhecidos) |
| sem versão | Publicação na nuvem (fora do escopo) | [A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md) e [Ficha 8](../09-fichas-do-caderno/ficha-08-prontidao-para-release.md) |

## 3. Lições aprendidas

Cada lição foi registrada no dia em que aconteceu, com o fato, a causa e a ação (Sommerville, 2018, seção 23.2.2). Detalhes no [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md).

| Lição | Em uma linha |
| --- | --- |
| L1 · Merge sem aprovação (03/12, PR #23; 04/12, PRs #30 a #34) | O revisor clicou em Merge achando que aprovava e, depois, cinco PRs foram juntados sem aprovação e fora de ordem; desde 04/12, só a conta do Vitor junta, de baixo para cima e com o pipeline verde (M06). |
| L2 · Estilo travando o pipeline (04/12, PRs #28 a #30) | Três PRs ficaram vermelhos só por formatação; o código é formatado antes do push e o pipeline fica com os testes e a cobertura (PR #24). |
| L3 · Trilha fora de ordem (04/12, PR #32) | Etapas gravadas no mesmo instante apareciam trocadas na trilha; agora há desempate pela ordem de gravação e um teste novo. |
| L4 · Caracterizar antes de refatorar (04/12, PR #28) | As regras saíram do `app.py` sem quebrar a esteira porque os testes de caracterização vieram antes; repetir em toda refatoração (Feathers, 2004). |
| L5 · Diagramas depois do código (04/12, PR #33) | UML, modelo de dados e telas foram desenhados depois do código; no próximo projeto, os diagramas e o protótipo entram antes do primeiro PR de funcionalidade. |

## Referências

- SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. p. 607 (critérios de sucesso, citada no A01), seção 23.2.2 (citada no A12) e seção 25.4 (citada no A11).
- FEATHERS, Michael C. *Working effectively with legacy code*. Upper Saddle River: Prentice Hall, 2004.
