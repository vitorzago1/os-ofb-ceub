# Git e GitHub: como o grupo organizou o versionamento

Repositório: [github.com/vitorzago1/os-ofb-ceub](https://github.com/vitorzago1/os-ofb-ceub), público. A branch principal é a `main`.

Os números abaixo foram conferidos em 05/12/2026 com `git` e com o `gh` (a linha de comando do GitHub). Eles valem até o PR #42, o último que entrou na `main` (05/12, 00h56). Depois deles veio o PR #43, com a revisão final da documentação e dos slides. No fim há os comandos para conferir.

## Resumo

| Item | Número |
| --- | --- |
| Commits na `main` (`git rev-list --count main`) | 58: 34 com mudanças e 24 de merge |
| Pull requests | 17, todos juntados: #23, #24 e #28 a #42 (12 deles direto na `main`) |
| Issues | 25: #1 a #22 (os defeitos D01 a D22) e #25 a #27 (as histórias F1, F2 e F3) |
| Tags | 3: `v1.0.0`, `v2.0.0-rc1` e `v2.0.0` |
| Releases publicadas no GitHub | 2: `v2.0.0-rc1` (pré-lançamento) e `v2.0.0` |
| Execuções do pipeline | 44: 41 verdes e 3 vermelhas |

No GitHub, issues e pull requests usam a mesma sequência de números. Por isso as histórias são #25 a #27 e os PRs pulam de #24 para #28.

## Como o grupo decidiu trabalhar

O processo mudou três vezes durante o projeto. Cada mudança está no registro de mudanças ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md)).

| Mudança | Data | O que o grupo decidiu |
| --- | --- | --- |
| M02 | 03/12 | Fluxo de Git no nível do grupo: sem proteção da `main`, marcos e rótulos opcionais, ruff e meta de 70% de cobertura fora do pipeline, e um guia com o passo a passo (o [guia de Git](05-guia-git-passo-a-passo.md)). Entrou pelo PR #24. |
| M03 | 03/12 | As mudanças passam a ser feitas com a ferramenta de IA (Claude Code), pela conta do GitHub do Vitor, em vez de cada integrante commitar na própria conta. O uso está declarado no README. |
| M06 | 04/12 | O grupo passa a usar só a conta do Vitor: os outros integrantes não aprovam nem juntam PRs. Todo PR entra na `main` pelo Vitor, de baixo para cima na pilha e com o pipeline verde. Como o GitHub não deixa o autor aprovar o próprio PR, a aprovação de outro integrante saiu da definição de pronto. |

O motivo da M06 é a lição L1, explicada mais abaixo.

## Uma branch e um PR por tarefa

Cada tarefa teve a sua branch, com o nome `vitor/<tarefa>` (as duas primeiras usaram `chore/<tarefa>`), e entrou por um pull request. Depois do merge, a branch foi apagada no GitHub; hoje só existe a `main` lá. O modelo de PR (`.github/pull_request_template.md`) pede três linhas: o que mudou, como testei e o pipeline.

| PR | Branch | Título | Entrou em | Merge (Brasília) |
| --- | --- | --- | --- | --- |
| #23 | `chore/pr0-ambiente-testes-ci` | chore: PR 0 com ambiente reproduzível, testes isolados e pipeline | `main` | 03/12 09:35 |
| #24 | `chore/simplifica-fluxo-git` | docs: simplifica o fluxo de Git do grupo e o pipeline | `main` | 04/12 17:16 |
| #28 | `vitor/camadas-e-caracterizacao` | refactor: camada de workflow e testes de caracterização | `main` | 04/12 17:16 |
| #29 | `vitor/f1-saldo-vigencia` | feat: F1 saldo e vigência na emissão + defeitos D04, D05, D06 e D13 | `main` | 04/12 17:17 |
| #30 | `vitor/f2-pendencias` | feat: F2 Minhas pendências + D08 parcial | `vitor/f1-saldo-vigencia` | 04/12 15:40 |
| #31 | `vitor/f3-alerta-atraso` | feat: F3 alerta de atraso + dados da demo + D18 | `vitor/f2-pendencias` | 04/12 15:39 |
| #32 | `vitor/defeitos-telas` | fix: defeitos de tela (D11, D12, D14, D16) e rota /health | `vitor/f3-alerta-atraso` | 04/12 15:39 |
| #33 | `vitor/documentacao-release` | docs: documentação da Release 2.0 | `vitor/defeitos-telas` | 04/12 15:39 |
| #34 | `vitor/gestao-e-fichas` | docs: gestão (Kit A01 a A12), fichas 1, 2, 9 e 10 e ensaio da retomada | `vitor/documentacao-release` | 04/12 15:38 |
| #35 | `vitor/documentacao-release` | docs: documentação da release, só a conta do Vitor (M06) e fichas 1 e 2 | `main` | 04/12 17:27 |
| #36 | `vitor/retomada-e-release-2.0.0` | docs: teste de retomada (M08) e notas da 2.0.0 | `main` | 04/12 17:58 |
| #37 | `vitor/repositorio-publico` | Ficha 10: repositório público | `main` | 04/12 19:51 |
| #38 | `vitor/sem-video` | docs: vídeo de reserva fora do plano (M09) | `main` | 04/12 22:46 |
| #39 | `vitor/entrega-organizada` | docs: entrega organizada pelos oito critérios do PI | `main` | 04/12 23:34 |
| #40 | `vitor/issues-fechadas` | docs: registra o fechamento das issues já corrigidas | `main` | 04/12 23:43 |
| #41 | `vitor/pendencias-finais` | docs: pendências que não dependiam do grupo | `main` | 05/12 00:23 |
| #42 | `vitor/slides-pdf` | docs: slides da apresentação em PDF | `main` | 05/12 00:56 |

### A pilha de PRs de 04/12

Os PRs #28 a #34 foram abertos em pilha: cada um partia da branch do anterior. Os PRs #28 a #33 foram abertos na manhã de 04/12, entre 08h01 e 08h57, e o #34 às 15h34. Numa pilha, o merge tem de ir de baixo para cima: primeiro o PR que aponta para a `main`. No desenho, cada seta vai do PR para a branch em que ele seria juntado.

```mermaid
flowchart RL
    p34["PR 34<br/>gestão e fichas"] --> p33["PR 33<br/>documentação"]
    p33 --> p32["PR 32<br/>defeitos de tela"]
    p32 --> p31["PR 31<br/>F3"]
    p31 --> p30["PR 30<br/>F2"]
    p30 --> p29["PR 29<br/>F1"]
    p29 --> p28["PR 28<br/>camadas"]
    p28 --> main(["main"])
```

Às 15h38 de 04/12, os PRs #30 a #34 foram juntados fora dessa ordem, cada um na branch do PR de baixo, e não na `main`. Como o #32 entrou antes do #33, a documentação (#33 e #34) ficou fora do caminho que chegava à `main` e voltou por um PR novo, o #35. No fim da tarde, já pela conta do Vitor, entraram na `main` o #24, o #28 e o #29 (que levou junto F2, F3 e os defeitos dos PRs #30 a #32) e depois o #35.

## Commits

Os 34 commits com mudanças foram feitos pela conta do Vitor, com o Claude Code (M03). O primeiro deles importa o código-base do professor e é a tag `v1.0.0`. Dos 24 commits de merge, 19 foram feitos pela conta do Vitor (11 merges de PR e 8 merges feitos na máquina para atualizar as branches da pilha, com mensagens como "chore: traz a formatação do ruff do PR anterior") e 5 pelo botão de merge do GitHub, nas contas de outros integrantes: o do PR #23 e os dos PRs #30, #31, #32 e #34. São os merges sem aprovação da lição L1.

O merge do PR #33 também foi feito pela conta do Gabriel (commit `a7b6ab6`), mas ficou fora do caminho que chega à `main` (ver a pilha acima). Por isso ele não aparece na contagem.

As mensagens começam pelo tipo da mudança:

| Tipo | Quando usar | Commits na `main` |
| --- | --- | --- |
| `feat:` | funcionalidade nova | 4 |
| `fix:` | correção de defeito | 5 |
| `docs:` | só documentação | 20 |
| `test:` | só testes | 1 |
| `refactor:` | muda a estrutura sem mudar o comportamento | 1 |
| `style:` | só formatação | 2 |
| `chore:` | tarefa de manutenção (aqui, a importação do código-base) | 1 |

Commits na `main` por dia (data do autor):

| Dia | Com mudanças | Merges |
| --- | --- | --- |
| 01/12 | 3 | 0 |
| 03/12 | 1 | 1 |
| 04/12 | 27 | 21 |
| 05/12 | 3 | 2 |

A maior parte do trabalho entrou em 04/12: os commits de código da Release 2.0 são de 08h01 a 08h52, e os de documentação vão de 08h33 de 04/12 a 00h55 de 05/12.

## Tags e releases

| Tag | Commit | Data | O que é |
| --- | --- | --- | --- |
| `v1.0.0` | `94578b0` | 01/12 | código-base do professor, sem mudanças (linha de base) |
| `v2.0.0-rc1` | `ded3a0e` (merge do PR #35) | 04/12 | Release 2.0 completa, antes do teste de retomada; publicada como pré-lançamento |
| `v2.0.0` | `5f8d912` (merge do PR #36) | 04/12 | mesmo código da rc1, confirmado pelo teste de retomada; é a release atual |

O que mudou em cada versão está no [CHANGELOG.md](../../CHANGELOG.md). Para voltar a uma versão, veja a seção 7 do [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md).

## Issues

- **#1 a #22: os 22 defeitos (D01 a D22)**, abertos em 01/12 no formato "obtido → esperado", com severidade, módulo, prioridade e como reproduzir. O mesmo formato está no modelo `.github/ISSUE_TEMPLATE/defeito.md`. Cada um tem os rótulos `bug`, de severidade (`sev: alta`, `sev: média`, `sev: baixa`), de prioridade MoSCoW (`prio: must`, `should`, `could` ou `won't`) e de módulo (`mod: ...`).
- **#25 a #27: as histórias** F1 (saldo e vigência), F2 (minhas pendências) e F3 (alerta de atraso), com os rótulos `enhancement`, prioridade e módulo.

O PR que resolve uma issue leva `Closes #N` na descrição, para o GitHub fechar a issue no merge. Em 04/12, à noite, 9 issues estavam fechadas (#1 a #7, #13 e #25) e 16 abertas. Das abertas:

- **Continuam abertas de propósito**, para a 2.1 ou a 3.0: #8 (D08, na parte do vínculo da contratada com o contrato), #9, #10, #17, #19, #20, #21 e #22.
- **Já estavam resolvidas na `v2.0.0`, mas tinham ficado abertas:** #11, #12, #14 e #16 (PR #32), #15 (PR #33), #18 e #27 (PR #31) e #26 (PR #30). Esses PRs tinham `Closes`, mas foram juntados em branches da pilha, e o GitHub só fecha a issue sozinho quando o PR entra na branch principal.

Às 23:38 de 04/12, essas oito foram fechadas à mão, cada uma com um comentário que aponta o PR da correção e a `v2.0.0`. Desde então são 17 issues fechadas e 8 abertas, todas de propósito.

## O pipeline como condição para o merge

O arquivo `.github/workflows/testes.yml` roda no GitHub Actions a cada push na `main` e a cada pull request. Ele instala o projeto do zero com o Python do `.python-version`, roda `pytest --cov` e publica o relatório de cobertura (`coverage.xml`). O resultado aparece no PR como o check **testes**.

- O PR #23 criou o pipeline, com ruff, testes e uma meta de cobertura que ainda não bloqueava.
- O PR #24 (M02) deixou no pipeline só a instalação, os testes e a cobertura. O ruff continua disponível para uso na máquina.
- As 3 execuções vermelhas do histórico foram em 04/12, por volta das 08h, nos PRs #28 a #30. Nas três, o passo do ruff falhou ("2 files would be reformatted") e o passo dos testes foi pulado, ou seja, os testes nem chegaram a rodar. Depois do commit só de formatação, o pipeline rodou os testes e eles passaram (lição L2).
- Desde a M06, todo merge na `main` aconteceu com o check verde, com uma ressalva no PR #29: às 17h17min22s a branch de destino dele foi trocada para a `main`, o que disparou uma execução nova. O merge saiu 27 s depois, com essa execução ainda rodando; ela terminou verde 57 s depois do merge. O mesmo commit já tinha passado no check às 15h41.
- Antes da M06, três PRs da pilha (#30, #31 e #33) foram juntados entre 15h39 e 15h40 com o pipeline da última versão ainda rodando; as três execuções terminaram verdes cerca de um minuto depois.

A `main` não tem regra de proteção no GitHub (M02). "Merge só com o pipeline verde" é um combinado do grupo, que o Vitor confere antes de clicar em *Merge* (M06).

## Lição L1: merges sem aprovação

Até 04/12, a definição de pronto pedia a aprovação de outro integrante antes do merge. Isso falhou duas vezes ([A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md), L1):

- **03/12, PR #23:** quem revisava clicou em *Merge pull request* às 09:35 achando que estava aprovando; a aprovação foi enviada às 09:46, depois do merge.
- **04/12, PRs #30 a #34:** entre 15h38 e 15h40, os cinco foram juntados sem aprovação, nas branches da pilha e fora de ordem (ver a pilha acima).

Nos dois casos o código não foi afetado e o pipeline continuou verde. O prejuízo foi na evidência e na ordem dos merges. A ação foi a M06: uma pessoa só junta os PRs, de baixo para cima na pilha, e nada entra na `main` sem o pipeline verde.

## Como conferir

```bash
git rev-list --count main          # commits na main
git log --oneline --first-parent main   # o caminho da main: um merge por PR
git tag -n1                        # as 3 tags
gh pr list --state all --limit 60  # os 17 PRs
gh issue list --state all --limit 100   # as 25 issues
gh run list --limit 60             # as execuções do pipeline
```
