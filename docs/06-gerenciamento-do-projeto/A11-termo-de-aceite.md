# A11 · Termo de aceite e encerramento

Encerrar é aceitar formalmente, transferir e aprender (Sommerville, 2018, seção 25.4; PMI, 2025). A tabela confere, item por item, o que precisa estar pronto para a Release 2.0 ser encerrada, com a evidência de cada item.

Situação em 05/12/2026. O que falta se completa até a defesa de 07/12.

| Item | Evidência | Situação | Responsável |
| --- | --- | --- | --- |
| Critérios de aceitação atendidos | Critérios de F1, F2 e F3 (issues #25 a #27) cobertos pelos testes test_rn01 a test_rn05, verdes no pipeline dos PRs #29 a #31 | Atendido; na main desde 04/12 | Felipe |
| Release final publicada | Tag v2.0.0, notas de versão e CHANGELOG.md | Atendido em 04/12 | Vitor |
| Arquivos de configuração e instalação | README, .env.example, .python-version e requirements.txt | Atendido (PR #23) | Vitor |
| Handover executado por outra equipe | Registro do teste de retomada ([roteiro de retomada, seção 9](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#9-teste-de-retomada)) | Em parte: feito em 04/12 pela ferramenta de IA, num clone novo, a pedido do Vitor (M08). O modelo pede outra equipe, por isso o item não está atendido por completo. No [A04](A04-cronograma.md) a tarefa N aparece como concluída porque a atividade foi feita | Vitor |
| Lições aprendidas registradas | [A12](A12-licoes-aprendidas.md), com as lições L1 a L5 | Atendido (PR #34, na main pelo #35) | Felipe |
| Aceite do patrocinador | Professor Uender Amaral · 07/12/2026, pedido no slide de aceite, no fim da apresentação | Pendente: 07/12 | Professor |

**Ensaio interno da retomada (04/12).** Antes do teste oficial, a ferramenta de IA, a pedido do Vitor, subiu o sistema num clone novo seguindo só o README: no ar em 13 segundos, `/health` ok, login ok e 95 testes passando. O ensaio não substitui o teste com outra equipe, mas achou um problema real: no macOS, `localhost:5000` responde 403 por causa do Receptor AirPlay. O README passou a avisar ([retomada, seção 9](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#9-teste-de-retomada)).

**Critério de sucesso do Termo de Abertura ([A01](A01-termo-de-abertura.md)):** prazo cumprido, critérios de aceitação atendidos, pipeline verde e aceite do professor. O pedido de aceite é feito no slide de aceite, em 07/12. Depois da defesa, este arquivo recebe a data e a decisão do professor.
