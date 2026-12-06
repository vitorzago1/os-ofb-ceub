# Testes automatizados e resultados

A suíte tem **95 testes**, todos com `pytest`, na pasta `tests/`. Os testes foram escritos com o Claude Code, pela conta do Vitor ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M03), a partir das regras de negócio da Release 2.0 e dos defeitos registrados nas issues. O Vitor responde pela suíte ([A06](../06-gerenciamento-do-projeto/A06-raci.md)).

## Resultados

Aqui separamos o que já estava registrado (04/12) do que rodamos de novo na revisão final (05/12).

### Registrado antes: máquina local, 04/12/2026

| Comando | Início (horário de Brasília) | Resultado | Tempo |
| --- | --- | --- | --- |
| `pytest -q` | 04/12/2026, 23:03 | **95 passaram**, 0 falharam | 45,84 s |
| `pytest --cov --cov-branch` | 04/12/2026, 23:04 | **95 passaram**, 0 falharam; cobertura total de **93%** | 46,28 s |
| `pytest --collect-only -q` | 04/12/2026, 23:05 | 95 testes encontrados | — |

- **Máquina:** Mac com Apple Silicon (arm64), macOS 26.3.1.
- **Versões:** Python 3.12.16, pytest 8.3.2, pytest-cov 7.1.0, coverage 7.18.0 (as de `requirements-dev.txt`).
- **Código testado:** o mesmo da `main` no commit `f5a0b30` (merge do PR #38). A branch `vitor/entrega-organizada`, onde os comandos rodaram, só muda documentação e comentários.

### Rodado nesta revisão: máquina local, 05/12/2026

| Comando | Início (horário de Brasília) | Resultado | Tempo |
| --- | --- | --- | --- |
| `pytest --cov --cov-report=term --cov-report=xml -q` | 05/12/2026, 19:20 | **95 passaram**, 0 falharam; cobertura total de **93%** (`app.py` 90%) | 46,94 s |
| `pytest --cov --cov-branch --cov-report=term --cov-report=xml -q` | 05/12/2026, 19:51 | **95 passaram**, 0 falharam; cobertura total de **93%** (`app.py` 90%) | 45,25 s |

- **Máquina e versões:** as mesmas de 04/12 (Mac arm64, macOS 26.3.1, Python 3.12.16, pytest 8.3.2, pytest-cov 7.1.0, coverage 7.18.0).
- **Código testado às 19:20:** a `main` no commit `b236041` (merge do PR #42). Em relação à `v2.0.0`, o código só mudou em dois comentários de documentação (docstrings), em `services.py` e `dados_demo.py`.
- **Código testado às 19:51:** a branch `vitor/revisao-final`, que parte do `b236041` e ainda não foi juntada na `main`. O código do sistema é o mesmo; a revisão só corrigiu um teste, `test_rn02_prazo_igual_ao_fim_passa_e_o_dia_seguinte_bloqueia`, que usava como prazo o dia 15/01/2027, e não o dia seguinte ao fim do contrato (01/01/2027), como diz o nome. O teste passava, mas não conferia a fronteira. Com a data corrigida, ele confere o que o nome diz: no último dia do contrato a emissão passa, e no dia seguinte é bloqueada.
- A tabela de cobertura saiu igual à de 04/12, arquivo por arquivo ([04 · Cobertura](04-cobertura.md)).

### No pipeline (GitHub Actions)

- **Registrado antes:** a execução [47463462247](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47463462247), disparada pelo merge do PR #38 em 04/12/2026, às 22:46. No log: Python 3.12.16 no Ubuntu, **95 testes encontrados, 95 passaram** em 61,91 s, cobertura total de **93%**.
- **Última até agora:** a execução [47475988493](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47475988493), disparada pelo merge do PR #42 em 05/12/2026, às 00:56. No log: **95 passaram** em 63,95 s, cobertura total de **93%** e `app.py` com 90%. Conferida em 05/12/2026 com `gh run view --log`.

Os números do pipeline são os mesmos da máquina local.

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

A maioria dos testes leva no nome o código da regra ou do defeito (`test_rn01_...`, `test_d04_...`). Assim, `pytest -k rn01` roda os testes da RN-01 que têm o código no nome. A ligação completa de cada teste com a sua regra ou defeito, inclusive dos que não têm o código no nome, está na [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md).

## O que os testes automatizados não mostram

- **Navegador de verdade:** os testes usam o `test_client` do Flask e leem o HTML da resposta. Eles não abrem o Chrome nem testam o notebook da apresentação.
- **Partes sem teste:** login com senha errada, bloqueio depois de 5 tentativas (ligado ao D09, ainda aberto), sair do sistema, cadastro de contrato novo com sucesso pela tela, busca e filtro por status, tela de Auditoria. A lista completa está em [04 · Cobertura](04-cobertura.md).
- **Regras que ainda não existem:** a segregação de funções (D21) não tem regra, então não tem teste.

## O que ainda precisa ser executado

| O quê | Quando | Quem | Por quê |
| --- | --- | --- | --- |
| Recriar o banco com `flask --app app seed` e rodar os cinco passos da demonstração na máquina da apresentação | antes da defesa, 07/12 | Matheus, que responde pela demonstração ([A06](../06-gerenciamento-do-projeto/A06-raci.md)); Vitor, dono do risco R2 ([A07](../06-gerenciamento-do-projeto/A07-riscos.md)) | O seed cria as datas a partir do dia em que roda, então o banco precisa ser recriado no dia. Os cinco passos já foram conferidos no Mac do Vitor em 05/12 (seção abaixo); se a apresentação for em outro notebook, eles precisam ser rodados nele |
| Repetir o teste de retomada com um colega de outra equipe | opcional, se der tempo até a defesa | Gabriel organiza ([roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md), seção 9) | O teste de 04/12 foi feito pela ferramenta de IA, não por outra equipe ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M08). Na ocasião, os 95 testes passaram no clone novo, com 93% de cobertura |

Já feito: o check `testes` passou no último commit dos PRs [#39](https://github.com/vitorzago1/os-ofb-ceub/pull/39) a [#42](https://github.com/vitorzago1/os-ofb-ceub/pull/42), antes de cada merge; o último entrou na `main` em 05/12, às 00:56.

### Testes do ensaio, em 05/12 (M11)

Não houve ensaio em grupo: cada integrante ensaia a própria fala sozinho ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M11). Os testes que o ensaio faria foram feitos em 05/12, à noite, pela ferramenta de IA, a pedido do Vitor, no Mac dele:

- **Suíte completa, às 21h44:** os 95 testes passaram, com 93% de cobertura (linha e ramo), na branch da revisão final.
- **Demonstração no navegador, por volta das 20h45:** os cinco passos da [demonstração](../08-apresentacao-e-defesa/04-demonstracao.md), num navegador de verdade. O banco foi criado na hora com `flask --app app seed`, e o sistema subiu na porta 5001, porque a 5000 estava ocupada pelo AirPlay.

| Passo | Usuário | Resultado esperado | O que apareceu |
| --- | --- | --- | --- |
| 1 | `gestor` | CT-002/2026 com R$ 100.000,00, R$ 95.000,00 comprometidos e R$ 5.000,00 de saldo | igual ao esperado |
| 2 | `gestor` | OS de R$ 6.000,00 recusada com "Valor excede o saldo de R$ 5.000,00." | igual; o painel continuou com 5 ordens e R$ 95.000,00 emitidos |
| 3 | `gestor` | OS de R$ 1.000,00 com prazo depois do fim recusada | "O prazo passa do fim da vigência do contrato (04/04/2027)."; nada foi gravado |
| 4 | `gestor` | cartão Atrasadas com 1 e a OS-2026-001 "Atrasada há 3 dias" | igual, com o filtro "Só atrasadas" marcado |
| 5 | `fiscaltec` | menu com 2 pendências; depois da Avaliação conforme, a OS-2026-002 vai para Avaliação de aderência e o contador cai para 1 | igual; a evidência "Rede testada em todas as salas do bloco B." ficou na trilha da ordem |

Uma observação, que não atrapalha o roteiro: depois do login, o sistema sempre abre o Painel, mesmo quando a pessoa tentou abrir outra página antes. No passo 5, isso não muda nada, porque o fiscal abre as pendências pelo menu.

> **Se a apresentação for em outro notebook:** antes da defesa, rodar nele a preparação da [demonstração](../08-apresentacao-e-defesa/04-demonstracao.md) e os cinco passos. No Mac do Vitor, isso já foi conferido.
