# 05 · Qualidade e testes

Critério 5 da rubrica do PI: suíte de testes passando no pipeline, cobertura medida e defeitos registrados como issues. Os arquivos estão na ordem de leitura.

| Arquivo | O que tem |
| --- | --- |
| [01-plano-de-testes.md](01-plano-de-testes.md) | o plano: objetivo, níveis e técnicas de teste, ambiente, como rodar e referências |
| [02-casos-de-teste.md](02-casos-de-teste.md) | os 31 casos de teste (CT-01 a CT-31), com entrada, resultado esperado e o teste automatizado de cada um |
| [03-testes-automatizados-e-resultados.md](03-testes-automatizados-e-resultados.md) | os 95 testes por arquivo, o resultado de 04/12/2026 e o que ainda falta executar |
| [04-cobertura.md](04-cobertura.md) | cobertura de linha e de ramo por arquivo e o que ficou sem teste |
| [05-pipeline.md](05-pipeline.md) | o workflow do GitHub Actions passo a passo e as últimas execuções na `main` |
| [06-registro-de-defeitos.md](06-registro-de-defeitos.md) | os 22 defeitos (D01 a D22) registrados como issues, com situação, correção e teste |

## Resumo em 04/12/2026

| Parte do critério | Evidência |
| --- | --- |
| Suíte passando no pipeline | 95 testes, 95 passaram na máquina local (`pytest -q`, 23:03) e no pipeline da `main` (execução 47463462247, 22:46) |
| Cobertura medida | 93% no total (linha e ramo), 90% no `app.py` e 100% no `models.py`; medida em toda execução do pipeline |
| Defeitos registrados como issues | 22 issues (#1 a #22): 14 corrigidos, 1 em parte (D08) e 7 abertos. No GitHub, 8 estão fechadas e 14 abertas, porque 6 corrigidas ainda não foram fechadas |

> **Falta:** o resultado do roteiro da demonstração no notebook da apresentação (ensaio de 06/12) e o fechamento das issues #11, #12, #14, #15, #16 e #18 no GitHub. Detalhes em [03](03-testes-automatizados-e-resultados.md) e [06](06-registro-de-defeitos.md).
