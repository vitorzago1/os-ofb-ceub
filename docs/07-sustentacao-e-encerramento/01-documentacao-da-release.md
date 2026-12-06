# Documentação da release v2.0.0

A Release 2.0 "Saldo, prazos e pendências" está publicada no GitHub como `v2.0.0`. Este arquivo junta num lugar só o que a versão tem, como conferir que é ela que está rodando, como voltar para uma versão anterior e o que ainda não funciona.

## Resumo

| Item | Registro |
| --- | --- |
| Versão | `v2.0.0` · Saldo, prazos e pendências |
| Data | 04/12/2026 (publicada às 17h58, horário de Brasília) |
| Página da release | https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0 |
| Versão candidata | `v2.0.0-rc1`, publicada em 04/12/2026 às 17h28 como pré-release, antes do teste de retomada |
| Linha de base | `v1.0.0`, o código-base entregue pelo professor, sem mudanças (01/12/2026) |
| Lista de mudanças | [CHANGELOG.md](../../CHANGELOG.md), seções `2.0.0` e `2.0.0-rc1` |
| Como instalar e usar | [README.md](../../README.md) e [roteiro de retomada](03-roteiro-de-retomada.md) |
| Versão rodando | `GET /health` responde `"versao": "2.0.0"` |

A `v2.0.0` tem o mesmo código da `v2.0.0-rc1`; muda só a documentação. A rc1 virou a versão final depois que o teste de retomada passou ([roteiro de retomada, seção 9](03-roteiro-de-retomada.md#9-teste-de-retomada)).

## Versões

| Tag | O que é |
| --- | --- |
| `v1.0.0` | código-base entregue pelo professor, sem mudanças (01/12/2026) |
| `v2.0.0-rc1` | Release 2.0 completa, antes do teste de retomada |
| `v2.0.0` | Release 2.0 confirmada pelo teste de retomada |

As versões seguem o versionamento semântico, e o CHANGELOG segue o formato Keep a Changelog.

## O que a versão contém

Resumo das notas da [v2.0.0-rc1](https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0-rc1) e da [v2.0.0](https://github.com/vitorzago1/os-ofb-ceub/releases/tag/v2.0.0). O texto completo está no [CHANGELOG.md](../../CHANGELOG.md).

### Funcionalidades novas

| Funcionalidade | O que faz | Regras | PR |
| --- | --- | --- | --- |
| F1 · Saldo e vigência | Bloqueia a emissão de OS/OFB acima do saldo do contrato ou com prazo fora da vigência. A edição do contrato não deixa o valor ficar abaixo do comprometido. A lista de contratos mostra Comprometido e Saldo, e o formulário de emissão mostra o saldo de cada contrato. | RN-01, RN-02, RN-03 | #29 |
| F2 · Minhas pendências | Tela `/pendencias` com as ordens que esperam uma ação do papel, ordenadas pela urgência, e o total no menu. Para o admin, "Todas em aberto". | RN-04 | #30 |
| F3 · Alerta de atraso | Selo "Atrasada há N dias", contador no painel e filtro "Só atrasadas". | RN-05 | #31 |

### Também entraram

- Dados de demonstração relativos à data de hoje, criados pelo comando `flask --app app seed` (`dados_demo.py`), e o teste `test_roteiro_demo`, que executa o roteiro da apresentação (PR #31).
- Rota `/health`, que confere o sistema e o banco e mostra a versão (PR #32).
- Testes de caracterização da esteira, escritos antes da refatoração (PR #28). No total são 95 testes, com cobertura de 93%.
- Regras de negócio separadas das rotas, em `workflow.py` (esteira) e `services.py` (saldo, vigência, atraso), sem mudar o comportamento da esteira (PR #28, [ADR-002](02-adrs/ADR-002-regras-numa-camada-de-servico.md)).
- Status, papéis e ações por extenso nas telas, e o filtro de status na ordem da esteira (PR #32).
- Ambiente reproduzível: `.python-version`, `.gitignore`, `.env.example`, `requirements-dev.txt`, `pyproject.toml`, versões fixadas no `requirements.txt` e o `config.py` lendo o `.env` (PR #23).
- Pipeline de testes no GitHub Actions a cada push na `main` e a cada pull request (PR #23). O pipeline roda só a instalação, os testes e a cobertura (PR #24).
- Guia de Git do grupo e modelo de pull request (PR #24), atualizados quando o grupo passou a usar só a conta do Vitor (PR #35, [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M06).
- Documentação: roteiro de retomada, ADR-001 a ADR-003, diagramas, matriz de rastreabilidade, planilha de testes, fichas do Caderno e o Kit A01 a A12 (PRs #33 a #35).
- Na `v2.0.0`: o registro do teste de retomada, o aviso no README para esperar `Running on` antes de abrir `127.0.0.1:5000` no macOS, e o Kit, o burndown e as fichas com a situação depois da retomada (PR #36).

### Defeitos tratados (15 dos 22)

| Defeito | Correção | PR |
| --- | --- | --- |
| D01 | o projeto exige Python 3.12, que tem `scrypt` | #23 |
| D02 | o seed virou o comando `flask --app app seed`; os testes usam banco em memória, recriado a cada teste | #23 |
| D03 | emissão acima do contrato, com prazo no passado ou em contrato vencido (F1) | #29 |
| D04 | valor só aceita números finitos com 2 casas, a partir de R$ 0,01 | #29 |
| D05 | edição de contrato com fim antes do início e espaços no número | #29 |
| D06 | número repetido de contrato ou de OS/OFB mostra aviso, e não erro 500 | #29 |
| D07 | ambiente reproduzível, com versões fixadas, `.python-version` e `.gitignore` | #23 |
| D08 (parcial) | a contratada não acessa mais Contratos, Relatórios nem o CSV | #30 |
| D11 | trilha e auditoria no horário de Brasília | #32 |
| D12 | valores em reais no padrão brasileiro e CSV com ponto e vírgula | #31 e #32 |
| D13 | evidência feita só de espaços não registra a etapa | #29 |
| D14 | formulário expirado e erro 500 usam a tela de erro do sistema | #32 |
| D15 | roteiro de demonstração do README com todos os passos da esteira | #33 |
| D16 | no CSV, texto que começa com `=`, `+`, `-` ou `@` não vira fórmula | #32 |
| D18 | ordem sem prazo não derruba mais a lista nem a tela da ordem | #31 |

Cada defeito tem um teste ou uma evidência na [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md).

### Depois da tag

Depois da `v2.0.0` mudou só a documentação (seção "Não lançado" do CHANGELOG): a Ficha 10 deixou de dizer que o repositório é privado (PR #37), o vídeo de reserva saiu do plano (PR #38, [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M09), a pasta `docs/` foi reorganizada pelos oito critérios do PI (PR #39), o fechamento à mão das issues já corrigidas foi registrado (PR #40), as pendências que não dependiam do grupo foram resolvidas (PR #41) e os slides entraram em PDF (PR #42). O código continua o da `2.0.0`; só mudaram dois comentários de documentação (docstrings), em `services.py` e `dados_demo.py`, que apontavam para caminhos antigos.

## Como a release é rastreada

Uma mudança de código segue este caminho: issue, pull request, pipeline verde e tag. Exemplo apresentado nos slides:

| Passo | Exemplo |
| --- | --- |
| Mudança | Issue #1, defeito D01 (severidade alta): o hash `scrypt` falhava no Python 3.9 do macOS |
| Versão | PR #23: Python 3.12 fixo, testes isolados e pipeline |
| Construção | pipeline verde: instala do zero e roda os testes |
| Release | tag `v2.0.0`, com notas de versão no GitHub |

Esse caminho segue o gerenciamento de configuração de Sommerville (2018, cap. 25): controle de versão, construção do sistema, gerência de mudanças e lançamento de releases.

## Como conferir a versão

```bash
git checkout v2.0.0
pip install -r requirements-dev.txt
pytest --cov
```

O resultado esperado é 95 testes passando e 93% de cobertura. Com o sistema no ar, `GET /health` responde `{"banco":"ok","status":"ok","versao":"2.0.0"}`.

## Como voltar para uma versão anterior

Do [roteiro de retomada, seção 7](03-roteiro-de-retomada.md#7-rollback-e-recuperação):

| Situação | O que fazer |
| --- | --- |
| A versão nova deu problema | `git checkout v2.0.0-rc1` (ou `v1.0.0`), `pip install -r requirements.txt` e suba de novo. |
| Precisa dos dados de antes | A 2.0 não mudou o esquema do banco (nenhuma tabela ou coluna nova, ADR-003). O mesmo `os_ofb.db` funciona na `v1.0.0` e na `v2.0.0`. |
| Backup | Com o sistema parado, copie o arquivo `os_ofb.db`. Para restaurar, coloque a cópia de volta no lugar. |
| Banco corrompido ou dados de teste demais | Apague o `os_ofb.db` e rode `flask --app app seed`. |

## Limitações conhecidas

Do README, seção "Limitações conhecidas":

- **Contratada sem vínculo com contrato (D08, parcial):** ela já não acessa Contratos nem Relatórios, mas vê ordens de todos os contratos, porque o sistema não liga usuário a contrato. Fica para a 3.0.
- **Sem segregação de funções (D21):** o admin pode executar todos os passos, inclusive os da contratada. Registrado como débito para a 3.0.
- **Credenciais de demonstração (D22):** chave secreta padrão no código e senhas na tela de login. Use sempre um `.env` com `SECRET_KEY` própria. Fica para a 2.1.
- **Abertos para a 2.1:** limite de login por IP (D09), auditoria de falhas de login (D10), clique duplo em "Registrar etapa" (D17), busca com `%` e acentos (D19) e verificação de integridade do Bootstrap (D20).
- **Regras da esteira:** depois de "Pendência documental", a ordem continua na fila do fiscal administrativo, embora quem precise agir seja a contratada; e ordem em correção ainda não tem prazo próprio. Os dois ficam para a 2.1.
- **SQLite:** suficiente para a disciplina, não para muitos usuários gravando ao mesmo tempo (ADR-001).
- **CT-001/2026:** o contrato de exemplo vence em 31/12/2026; depois disso ele não aceita ordem nova, como manda a RN-02. A demonstração usa o CT-002, com datas relativas a hoje.

Pelo CHANGELOG, ficam em aberto D09, D10, D17, D19, D20 e D22 (2.1), e D21 e o restante do D08, o vínculo da contratada com os contratos dela (3.0). Os riscos de quem for operar o sistema estão no [roteiro de retomada, seção 8](03-roteiro-de-retomada.md#8-riscos-conhecidos).

## Referência

SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Cap. 25 (Gerenciamento de configuração).
