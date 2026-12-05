# Testes automatizados e resultados

A suíte tem **95 testes**, todos com `pytest`, na pasta `tests/`. Os testes foram escritos com o Claude Code, pela conta do Vitor ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M03), a partir das regras de negócio da Release 2.0 e dos defeitos registrados nas issues. O Vitor responde pela suíte ([A06](../06-gerenciamento-do-projeto/A06-raci.md)).

## Resultado da última execução

### Na máquina local, em 04/12/2026

| Comando | Início (horário de Brasília) | Resultado | Tempo |
| --- | --- | --- | --- |
| `pytest -q` | 04/12/2026, 23:03 | **95 passaram**, 0 falharam | 45,84 s |
| `pytest --cov --cov-branch` | 04/12/2026, 23:04 | **95 passaram**, 0 falharam; cobertura total de **93%** | 46,28 s |
| `pytest --collect-only -q` | 04/12/2026, 23:05 | 95 testes encontrados | — |

- **Máquina:** Mac com Apple Silicon (arm64), macOS 26.3.1.
- **Versões:** Python 3.12.16, pytest 8.3.2, pytest-cov 7.1.0, coverage 7.18.0 (as de `requirements-dev.txt`).
- **Código testado:** o mesmo da `main` no commit `f5a0b30` (merge do PR #38). A branch `vitor/entrega-organizada`, onde os comandos rodaram, só muda documentação e comentários.

### No pipeline (GitHub Actions)

A última execução na `main` foi a [47463462247](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47463462247), disparada pelo merge do PR #38 em 04/12/2026, às 22:46. No log: Python 3.12.16 no Ubuntu, **95 testes encontrados, 95 passaram** em 61,91 s, cobertura total de **93%**. Os mesmos números da execução local.

Como o pipeline funciona e as últimas execuções: [05 · Pipeline](05-pipeline.md).

## Testes por arquivo

Contagem de `pytest --collect-only -q` (04/12/2026, 23:05). Um teste pode rodar várias vezes com valores diferentes (`@pytest.mark.parametrize`); por isso há 69 funções de teste e 95 testes coletados.

| Arquivo | Funções | Testes | O que cobre |
| --- | --- | --- | --- |
| `tests/test_ambiente.py` | 7 | 7 | Ambiente e saúde: Python com `scrypt` (D01), senha que não fica em texto puro (RF-01), banco em memória e seed que pode rodar de novo (D02), comando `flask --app app seed`, rota `/health` respondendo e avisando quando o banco cai (RF-04) |
| `tests/test_app.py` | 3 | 3 | Os 3 testes originais da v1.0.0: página de login, redirecionamento sem login e login com painel (RF-02) |
| `tests/test_caracterizacao.py` | 6 | 14 | A esteira de fiscalização como já funcionava antes da refatoração: fluxo completo de "emitida" a "paga", as três voltas (4 casos), papel sem permissão, evidência curta, matriz papel × status × ação (6 papéis) e ordem paga sem ação (RF-03) |
| `tests/test_defeitos.py` | 18 | 27 | Defeitos corrigidos: D04 (7 valores inválidos e o R$ 0,01 aceito), D05, D06, D11, D12, D13, D14, D16 e a ordem da trilha quando duas etapas têm a mesma hora |
| `tests/test_f1_saldo_vigencia.py` | 17 | 17 | F1, Saldo e vigência (issue #25): RN-01, RN-02 e RN-03, primeiro só a regra (com data fixa) e depois pelas telas; formato R$ brasileiro e "hoje" no horário de Brasília |
| `tests/test_f2_pendencias.py` | 8 | 15 | F2, Minhas pendências (issue #26): RN-04 para cada um dos 6 papéis, ação da contratada, contador do menu, visão do admin e ordenação; D08 parcial (3 rotas e o menu) |
| `tests/test_f3_atraso.py` | 9 | 11 | F3, Alerta de atraso (issue #27): RN-05 (vencida, prazo hoje, já entregue em 3 status, sem prazo), lista, painel, filtro "Só atrasadas" e atrasadas primeiro nas pendências; D18 |
| `tests/test_roteiro_demo.py` | 1 | 1 | O roteiro A da apresentação, com os dados do seed: contratos com saldo, OS acima do saldo bloqueada, prazo depois da vigência bloqueado, painel com 1 atrasada, e o `fiscaltec` registra a avaliação conforme e vê o contador de pendências cair |
| **Total** | **69** | **95** | |

Cada teste leva o código da regra ou do defeito no nome (`test_rn01_...`, `test_d04_...`). Assim, `pytest -k rn01` roda só os testes da RN-01, e a [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md) liga cada teste ao seu requisito.

## O que os testes automatizados não mostram

- **Navegador de verdade:** os testes usam o `test_client` do Flask e leem o HTML da resposta. Eles não abrem o Chrome nem testam o notebook da apresentação.
- **Partes sem teste:** login com senha errada, bloqueio depois de 5 tentativas (ligado ao D09, ainda aberto), sair do sistema, cadastro de contrato novo com sucesso pela tela, busca e filtro por status, tela de Auditoria. A lista completa está em [04 · Cobertura](04-cobertura.md).
- **Regras que ainda não existem:** a segregação de funções (D21) não tem regra, então não tem teste.

## O que ainda precisa ser executado

| O quê | Quando | Quem | Por quê |
| --- | --- | --- | --- |
| Rodar o roteiro A do README no notebook da apresentação, depois de `flask --app app seed`, no navegador | ensaio de domingo, 06/12/2026 | Matheus, que responde pela demonstração ([A06](../06-gerenciamento-do-projeto/A06-raci.md)); Vitor, dono do risco R2 ([A07](../06-gerenciamento-do-projeto/A07-riscos.md)) | O `test_roteiro_demo` prova os passos no código, mas não a máquina nem o navegador do dia. O seed cria as datas a partir de hoje, então os dados precisam ser gerados no próprio notebook |
| Conferir o check `testes` verde no [PR #39](https://github.com/vitorzago1/os-ofb-ceub/pull/39) antes do merge | antes do envio no AVA (até 07/12/2026, 23:59) | Vitor (M06) | PR aberto em 04/12, à noite; o pipeline roda a cada novo commit nele |
| Repetir o teste de retomada com um colega de outra equipe | opcional, se der tempo até a defesa | Gabriel organiza ([roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md), seção 9) | O teste de 04/12 foi feito pela ferramenta de IA, não por outra equipe ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M08). Na ocasião, os 95 testes passaram no clone novo, com 93% de cobertura |

> **Falta:** o resultado do roteiro no notebook da apresentação (06/12). Depois do ensaio, anotar aqui a data, quem rodou e se cada passo deu o resultado esperado.
