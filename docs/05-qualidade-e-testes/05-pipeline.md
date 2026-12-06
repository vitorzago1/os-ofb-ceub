# Pipeline de testes (GitHub Actions)

O pipeline é um robô do GitHub que, a cada mudança, baixa o código numa máquina limpa, instala tudo e roda os testes com cobertura. Se um teste falha, ele fica vermelho e avisa no pull request. A configuração está em [`.github/workflows/testes.yml`](../../.github/workflows/testes.yml). Ele entrou no PR #23 e foi simplificado no PR #24 ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M02).

## Quando ele roda

```yaml
on:
  push:
    branches: [main]
  pull_request:
```

- **A cada push na `main`**, ou seja, a cada merge de PR.
- **A cada pull request**, para qualquer branch de destino, e de novo a cada commit novo no PR.
- Push numa branch que ainda não tem PR **não** dispara o pipeline.

O pipeline só tem permissão de leitura do repositório (`permissions: contents: read`).

## O que ele faz, passo a passo

Tudo roda num job chamado `testes`, numa máquina Ubuntu (`runs-on: ubuntu-latest`).

| # | Passo no arquivo | O que faz, em palavras simples |
| --- | --- | --- |
| 1 | `actions/checkout@v4` | baixa o código do commit que disparou o pipeline |
| 2 | `actions/setup-python@v5` | instala o Python da versão escrita em `.python-version` (3.12) e guarda os pacotes baixados em cache, com base no `requirements-dev.txt`, para a próxima vez ser mais rápida |
| 3 | Instalar dependências | `pip install -r requirements-dev.txt`: Flask, pytest, pytest-cov e o resto, todos com versão fixa |
| 4 | Testes com cobertura | `pytest --cov --cov-report=term-missing --cov-report=xml`: roda os 95 testes, mostra no log a tabela de cobertura com as linhas sem teste e grava o `coverage.xml`. Se algum teste falhar, o passo falha e o check fica vermelho |
| 5 | Publicar relatório de cobertura | envia o `coverage.xml` como artefato chamado **cobertura**. Tem `if: always()`, então o relatório é guardado até quando um teste falha |

O ruff (verificador de estilo) não roda no pipeline desde a M02; ele continua disponível para uso local.

## O check `testes` e o artefato `cobertura`

- **Check `testes`:** é o nome do job. Ele aparece em cada pull request, na parte de baixo, como verde (passou) ou vermelho (falhou). O selo "Testes" no topo do README mostra o resultado da `main`.
- **Artefato `cobertura`:** fica na página de cada execução, em *Actions* → execução → *Artifacts*. Também dá para baixar pelo terminal: `gh run download <número da execução> -n cobertura`. Na última execução da `main` (47475988493) o arquivo tinha 2.189 bytes.

## Últimas execuções na `main`

Comando: `gh run list --branch main --limit 5`, rodado em 05/12/2026. Horários convertidos para o horário de Brasília.

| Execução | O que disparou | Início | Duração | Resultado |
| --- | --- | --- | --- | --- |
| [47475988493](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47475988493) | merge do PR #42 | 05/12/2026, 00:56 | 1 min 22 s | sucesso |
| [47472977482](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47472977482) | merge do PR #41 | 05/12/2026, 00:23 | 1 min 22 s | sucesso |
| [47469228376](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47469228376) | merge do PR #40 | 04/12/2026, 23:43 | 1 min 20 s | sucesso |
| [47468373405](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47468373405) | merge do PR #39 | 04/12/2026, 23:34 | 1 min 21 s | sucesso |
| [47463462247](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47463462247) | merge do PR #38 | 04/12/2026, 22:46 | 1 min 16 s | sucesso |

No log da execução mais recente (47475988493), todos os passos deram sucesso: 95 testes encontrados, **95 passaram** em 63,95 s, cobertura total de **93%** (`app.py` com 90%), e o artefato `cobertura` foi enviado.

O GitHub mostrou um aviso nessa execução: as versões das actions usadas (`checkout@v4`, `setup-python@v5`, `upload-artifact@v4`) foram feitas para o Node.js 20, que está sendo descontinuado, e o GitHub as rodou no Node.js 24. É só um aviso: não muda o resultado dos testes. Dá para atualizar essas versões depois da entrega.

## Histórico: o pipeline já barrou mudança

Comando: `gh run list --limit 200`, em 05/12/2026. Até o merge do PR #42 foram 44 execuções: 12 em push na `main` (todas com sucesso) e 32 em pull requests (29 com sucesso e 3 com falha).

As 3 falhas foram em 04/12/2026, entre 08:01 e 08:07, nos PRs #28, #29 e #30. Todas no passo "Lint e formatação (ruff)", que o workflow desses PRs ainda tinha: o ruff achou 2 arquivos fora do formato em cada um. Como esse passo vinha antes, o passo dos testes foi pulado nessas três execuções; os testes não chegaram a rodar. Os PRs foram corrigidos e ficaram verdes, ainda com o ruff, antes do merge. Depois, com o PR #24 (M02), o ruff e o passo que conferia a meta de 70% saíram do pipeline.

## Regra do grupo: só entra na `main` com o check verde

Desde 04/12, todo PR entra na `main` pelo Vitor e com o pipeline verde ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M06). O GitHub não bloqueia sozinho: a `main` está sem proteção de branch, por decisão do grupo (M02). A consulta `gh api repos/vitorzago1/os-ofb-ceub/branches/main/protection` respondeu "Branch not protected" em 04/12/2026. Por isso a regra depende de quem faz o merge conferir o check.

Conferência feita em 04/12/2026 e repetida em 05/12/2026 com `gh pr view <número> --json statusCheckRollup,mergedAt`: os 12 PRs que entraram direto na `main` (#23, #24, #28, #29 e #35 a #42) tinham o check `testes` verde no último commit antes do merge. Uma ressalva no #29: às 17h17min22s de 04/12 a branch de destino dele foi trocada para a `main`, e isso disparou uma execução nova. O merge saiu 27 s depois, com essa execução ainda rodando; ela terminou verde 57 s depois do merge. O mesmo commit já tinha o check verde desde as 15h41. Os PRs #30 a #34 foram juntados nas branches da pilha, e não na `main` (lição L1, [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md)). O código deles chegou à `main` pelos PRs #29 e #35, ambos com o check verde.

Como abrir um PR e acompanhar o pipeline: [guia de Git](../04-ambiente-implementacao-e-versionamento/05-guia-git-passo-a-passo.md).
