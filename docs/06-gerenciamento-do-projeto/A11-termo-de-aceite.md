# A11 · Termo de aceite e encerramento

Encerrar um projeto é ter o aceite formal, passar o sistema adiante e registrar o que se aprendeu (SOMMERVILLE, 2018; PMI, 2025). A tabela confere o que precisa estar pronto para fechar a Release 2.0.

| Item | Evidência | Situação | Responsável |
| --- | --- | --- | --- |
| Critérios de aceitação atendidos | Critérios de F1, F2 e F3 (issues #25 a #27) cobertos por testes verdes no pipeline | Atendido | Felipe |
| Release final publicada | Tag v2.0.0, notas de versão e CHANGELOG | Atendido em 04/12 | Vitor |
| Arquivos de configuração e instalação | README, .env.example, .python-version e requirements.txt | Atendido (PR #23) | Vitor |
| Handover executado por outra equipe | Teste de retomada, no roteiro de retomada | Em parte: feito pela IA num clone novo | Vitor |
| Lições aprendidas registradas | A12 com cinco lições | Atendido | Felipe |
| Aceite do patrocinador | Professor Uender Amaral, pedido na defesa de 07/12 | Pendente | Professor |

O handover ficou "em parte" porque o modelo pede outra equipe. A gente não conseguiu organizar isso a tempo, então em 04/12 a IA clonou o projeto numa pasta vazia e subiu o sistema seguindo só o README. Deu certo e ainda achou um problema real: no Mac, abrir o endereço antes de o servidor terminar de subir dá erro 403 por causa do AirPlay, e o README passou a avisar. Os detalhes estão no [roteiro de retomada](../07-sustentacao-e-encerramento/01-roteiro-de-retomada.md).

O critério de sucesso do Termo de Abertura tinha cinco partes. O prazo foi cumprido, porque a v2.0.0 saiu em 04/12 e o objetivo era até 06/12. Os critérios de aceitação e o pipeline verde também foram atendidos. Grupo coeso e aceite do professor só dá para saber na defesa.

O que ficou para depois:

- 2.1: os defeitos que ficaram abertos (listados no [CHANGELOG](../../CHANGELOG.md), em "Em aberto"), a glosa com valor e o cancelamento de ordem, que eram Could no MoSCoW, e duas regras da esteira que faltam;
- 3.0: a separação de funções, o resto do acesso da contratada, os itens Won't e a troca do SQLite por um banco gerenciado;
- sem versão: a publicação na nuvem, que ficou fora do escopo.

Ainda falta: o ensaio individual (06/12); o envio no AVA, cada um pela própria conta (até 07/12), com os slides, os 10 documentos, a planilha do Kit e os links do repositório e da release; a defesa com o pedido de aceite (07/12); e, depois dela, o Vitor anotar aqui a data e a decisão do professor.

Ainda falta, se der tempo: o Gabriel organizar o teste de retomada com um colega de outra equipe.
