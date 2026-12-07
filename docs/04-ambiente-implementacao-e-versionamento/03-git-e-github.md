# Git e GitHub

O repositório é público, em [github.com/vitorzago1/os-ofb-ceub](https://github.com/vitorzago1/os-ofb-ceub), e a branch principal é a `main`.

## Como a gente usou

- Branch: cada tarefa teve a sua branch, com o nome `vitor/nome-da-tarefa` (as duas primeiras foram `chore/...`).
- Pull request: cada branch entrou na `main` por um PR. O modelo de PR pede três linhas: o que mudou, como testei e o pipeline.
- Pipeline: o GitHub Actions roda os testes em todo PR e em todo push na `main`. O combinado é só juntar com o check verde. A `main` não tem proteção no GitHub, então quem faz o merge confere o check.
- Issues: os 22 defeitos viraram as issues #1 a #22, e as três histórias, as issues #25 a #27. O PR que resolve uma issue leva `Closes #N` na descrição.
- Tags: `v1.0.0` (01/12, o código do professor), `v2.0.0-rc1` e `v2.0.0` (as duas em 04/12). As duas últimas também estão publicadas como releases.

Desde 01/12, as mudanças saíram pela conta do Vitor, uma etapa por PR. Fora isso, o Matheus aprovou e juntou o PR #23 (03/12), e o Gabriel juntou os PRs #30 a #34 (04/12), cada um pela própria conta. O passo a passo está no [guia de Git](04-guia-git-passo-a-passo.md).

## Os números

Recorte consultado em 06/12, até o PR #43. Os PRs seguintes trouxeram revisões da entrega:

- 18 pull requests juntados: #23, #24 e #28 a #43. A lista está em [github.com/vitorzago1/os-ofb-ceub/pulls?q=is%3Apr+is%3Amerged](https://github.com/vitorzago1/os-ofb-ceub/pulls?q=is%3Apr+is%3Amerged).
- 61 commits na `main`: 36 com mudanças e 25 de merge.
- 46 execuções do pipeline: 43 verdes e 3 vermelhas.
- 25 issues: 17 fechadas e 8 abertas de propósito, que ficam para a 2.1 ou a 3.0.

As 3 execuções vermelhas foram na manhã de 04/12, nos PRs #28 a #30. O ruff, que ainda estava no pipeline, achou arquivos fora do formato, e os testes nem chegaram a rodar. Depois de formatar o código, os três ficaram verdes.

## Os merges sem revisão e a conta única

No começo, o combinado era outro integrante aprovar o PR antes do merge. Em dois momentos, esse passo não saiu como a gente tinha planejado.

- Em 03/12, o merge do PR #23 saiu da conta do Matheus: quem revisava clicou em "Merge" achando que estava aprovando, e a aprovação ficou registrada depois do merge.
- Em 04/12, à tarde, os PRs #30 a #34 foram juntados pela conta do Gabriel, sem aprovação e fora de ordem, cada um na branch do PR de baixo na pilha, e não na `main`. A documentação dos PRs #33 e #34 ficou fora do caminho até a `main` e voltou por um PR novo, o #35.

O código não foi afetado e os testes continuaram passando, mas a ordem dos merges e a evidência da revisão se perderam. Então, ainda em 04/12, o grupo decidiu usar só a conta do Vitor: ele junta os PRs, de baixo para cima na pilha, e só com o pipeline verde. Como o GitHub não deixa o autor aprovar o próprio PR, a aprovação de outro integrante saiu do combinado. Essa história está nas [lições aprendidas](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md).
