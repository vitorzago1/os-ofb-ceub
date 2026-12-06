# 05 · Qualidade e testes

Critério 5 da rubrica do PI: suíte de testes passando no pipeline, cobertura medida e defeitos registrados como issues. Os arquivos estão na ordem de leitura.

| Arquivo | O que tem |
| --- | --- |
| [01-plano-de-testes.md](01-plano-de-testes.md) | o plano: objetivo, níveis e técnicas de teste, ambiente, como rodar e referências |
| [02-casos-de-teste.md](02-casos-de-teste.md) | os 31 casos de teste (CT-01 a CT-31), com entrada, resultado esperado e o teste automatizado de cada um |
| [03-testes-automatizados-e-resultados.md](03-testes-automatizados-e-resultados.md) | os 95 testes por arquivo, os resultados de 04/12/2026 e de 05/12/2026 e o que ainda falta executar |
| [04-cobertura.md](04-cobertura.md) | cobertura de linha e de ramo por arquivo e o que ficou sem teste |
| [05-pipeline.md](05-pipeline.md) | o workflow do GitHub Actions passo a passo e as últimas execuções na `main` |
| [06-registro-de-defeitos.md](06-registro-de-defeitos.md) | os 22 defeitos (D01 a D22) registrados como issues, com situação, correção e teste |

## Resumo em 05/12/2026

| Parte do critério | Evidência |
| --- | --- |
| Suíte passando no pipeline | 95 testes. Registrado antes: 95 passaram na máquina local (04/12, 23:03) e no pipeline da `main` (execução 47463462247, 04/12, 22:46). Desde então, a `main` passou em todas as execuções; a última é a 47475988493 (merge do PR #42, 05/12, 00:56). Na revisão final, rodamos de novo na máquina local: 95 passaram às 19:20, na `main`, e às 19:51, na branch da revisão, depois de corrigir a data de um teste da RN-02 |
| Cobertura medida | 93% no total (linha e ramo), 90% no `app.py` e 100% no `models.py`; medida em toda execução do pipeline |
| Defeitos registrados como issues | 22 issues (#1 a #22): 14 corrigidos e fechados no GitHub, 1 em parte (D08) e 7 abertos |

Em 05/12, à noite, a ferramenta de IA fez os testes do ensaio no Mac do Vitor (M11): a suíte completa passou (95 testes, 93% de cobertura), e os cinco passos da demonstração deram o resultado esperado no navegador ([03](03-testes-automatizados-e-resultados.md#testes-do-ensaio-em-0512-m11)). Se a apresentação for em outro notebook, os cinco passos precisam ser rodados nele antes da defesa.
