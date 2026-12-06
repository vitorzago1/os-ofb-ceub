# 04 · Ambiente, implementação e versionamento

Critério 4 do PI: ambiente reproduzível por terceiros, histórico de commits, branches e pull requests, MVP funcionando.

| # | Arquivo | O que tem |
| --- | --- | --- |
| 1 | [01-tecnologias.md](01-tecnologias.md) | as tecnologias usadas, com as versões fixadas no repositório e para que serve cada uma |
| 2 | [02-instalacao-e-execucao.md](02-instalacao-e-execucao.md) | como instalar e rodar o sistema do zero, o comando `seed`, as variáveis de ambiente e os testes |
| 3 | [03-estrutura-do-codigo.md](03-estrutura-do-codigo.md) | a árvore de arquivos, o papel de cada um, as rotas e o caminho de um pedido |
| 4 | [04-git-e-github.md](04-git-e-github.md) | como o grupo organizou o Git e o GitHub: branches, PRs #23 a #42, tags, issues, pipeline e a lição L1 |
| 5 | [05-guia-git-passo-a-passo.md](05-guia-git-passo-a-passo.md) | o passo a passo de branch, commit, pull request e merge, e o que fazer quando dá erro |

**Ambiente reproduzível:** o sistema subiu do zero num clone novo, seguindo só o README, em 14 segundos (teste de retomada de 04/12). O teste foi feito pela ferramenta de IA, e não por outra equipe (M08); os detalhes estão em [02-instalacao-e-execucao.md](02-instalacao-e-execucao.md).

**MVP funcionando:** a versão `v2.0.0`, com F1, F2 e F3, está publicada no GitHub, e os 95 testes passam no pipeline. O roteiro da demonstração é executado pelo teste `test_roteiro_demo`.
