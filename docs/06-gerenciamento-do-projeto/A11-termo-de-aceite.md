# A11 · Termo de aceite e encerramento

Para fechar a 2.0, a gente precisava do aceite do professor, de um jeito de passar o sistema para outra equipe e do registro do que aprendeu. Esses passos seguem o que Sommerville (2018) e o PMI (2025) descrevem para o encerramento.

O Felipe acompanhou os critérios de aceitação. Os testes das melhorias F1, F2 e F3, das issues #25 a #27, passaram no pipeline. Ele também acompanhou o registro das cinco lições aprendidas do A12.

O Vitor ficou com a publicação e a retomada. A versão final saiu em 04/12, com a tag v2.0.0, as notas da versão e o CHANGELOG. O PR #23 é a evidência dos arquivos de instalação e configuração: README, .env.example, .python-version e requirements.txt.

A retomada ficou parcialmente concluída. O teste rodou em um clone novo. O registro ficou no roteiro de retomada, sob acompanhamento do Vitor. O aceite formal ainda estava pendente e seria pedido ao professor Uender Amaral na defesa de 07/12.

O handover ficou "em parte" porque o modelo pede outra equipe. A gente não conseguiu organizar isso a tempo, então, em 04/12, o teste foi rodado em uma pasta vazia, seguindo só o README. Deu certo e ainda achou um problema real: no Mac, abrir o endereço antes de o servidor terminar de subir dá erro 403 por causa do AirPlay, e o README passou a avisar. Os detalhes estão no [roteiro de retomada](../07-sustentacao-e-encerramento/01-roteiro-de-retomada.md).

No Termo de Abertura, a gente definiu cinco condições para considerar o projeto bem-sucedido. A versão 2.0.0 saiu em 04/12, antes do prazo de 06/12. Os critérios de aceitação foram atendidos e o pipeline ficou verde. O trabalho em equipe na apresentação e o aceite do professor ainda dependiam da defesa.

Para concluir o A11, o Felipe acompanha o pedido de aceite e o Vitor registra a data e a decisão do professor após a defesa. Quando houver uma retomada externa, o Vitor anota quem fez a verificação, em qual ambiente e qual foi o resultado, seguindo o [roteiro de retomada](../07-sustentacao-e-encerramento/01-roteiro-de-retomada.md).

O que ficou para depois:

- 2.1: os defeitos que ficaram abertos (listados no [CHANGELOG](../../CHANGELOG.md), em "Em aberto"), a glosa com valor e o cancelamento de ordem, que eram Could no MoSCoW, e duas regras da esteira que faltam;
- 3.0: a separação de funções, o resto do acesso da contratada, os itens Won't e a troca do SQLite por um banco gerenciado;
- sem versão: a publicação na nuvem, que ficou fora do escopo.

Ainda falta: o ensaio individual (06/12); o envio no AVA, cada um pela própria conta (até 07/12), com os slides, os 10 documentos, a planilha do Kit e os links do repositório e da release; a defesa com o pedido de aceite (07/12); e, depois dela, o Vitor anotar aqui a data e a decisão do professor.

Ainda falta, se der tempo: o Gabriel organizar o teste de retomada com um colega de outra equipe.
