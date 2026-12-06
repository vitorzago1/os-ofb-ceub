# OS/OFB Lab · Release 2.0 "Saldo, prazos e pendências"

Sistema didático de execução e fiscalização de Ordens de Serviço ou de Fornecimento de Bens (OS/OFB) em contratos públicos: o gestor emite a ordem dentro de um contrato, a contratada entrega e os fiscais conduzem os recebimentos, a avaliação, o faturamento e o pagamento, com trilha de auditoria em cada passo.

Projeto Integrador de Engenharia de Software (CEUB, 2026), evolução do código-base do Prof. Uender Amaral. Grupo: Felipe Moura, Gabriel Guimarães, Matheus Santiago e Vitor Zago.

![Testes](https://github.com/vitorzago1/os-ofb-ceub/actions/workflows/testes.yml/badge.svg)

## O que há de novo na 2.0

| Funcionalidade | O que faz | Regra |
| --- | --- | --- |
| **F1 · Saldo e vigência** | Bloqueia a emissão de OS/OFB acima do saldo do contrato ou com prazo fora da vigência. A lista de contratos mostra Comprometido e Saldo. | RN-01, RN-02, RN-03 |
| **F2 · Minhas pendências** | Cada papel vê numa tela só as ordens que esperam uma ação dele, com o total no menu. Para o admin, a tela se chama "Todas em aberto". | RN-04 |
| **F3 · Alerta de atraso** | Ordem emitida com prazo vencido ganha o selo "Atrasada há N dias". O painel conta as atrasadas e a lista tem o filtro "Só atrasadas". | RN-05 |

Também entraram: as regras separadas em `workflow.py` e `services.py` (ADR-002), 15 dos 22 defeitos levantados tratados, o D08 em parte (ver [rastreabilidade](docs/01-jornada-evidenciada/02-matriz-de-rastreabilidade.md)), telas no padrão brasileiro (valores, datas, status com acento, hora de Brasília), CSV que abre em colunas no Excel, telas de erro próprias e a rota `/health`.

## Requisitos

- **Python 3.12**, a versão fixada em `.python-version`. O Python 3.9 que vem no macOS usa LibreSSL, não tem `scrypt` e o sistema não sobe (defeito D01). Instale o 3.12 pelo python.org ou pelo Homebrew.
- Git.

## Execução no Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python app.py
```

## Execução no Linux, WSL2 ou macOS

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

Acesse `http://127.0.0.1:5000` depois que o terminal mostrar `Running on http://127.0.0.1:5000`. No macOS, use esse endereço, e não `localhost:5000`: o Receptor AirPlay do macOS também usa a porta 5000 e responde 403 em `localhost` (e em `127.0.0.1`, enquanto o sistema ainda não subiu). Para usar outra porta, suba com `flask --app app run --port 5001`. O `python app.py` cria o banco e os dados de demonstração e sobe o sistema. Para só preparar o banco, sem subir o servidor, use `flask --app app seed`; para subir depois, `flask --app app run`. O passo a passo completo, com rollback e riscos, está no [roteiro de retomada](docs/07-sustentacao-e-encerramento/03-roteiro-de-retomada.md).

## Usuários de demonstração

| Usuário | Papel |
| --- | --- |
| `admin` | Administrador |
| `gestor` | Gestor do contrato |
| `fiscaltec` | Fiscal técnico |
| `fiscalreq` | Fiscal requisitante |
| `fiscaladm` | Fiscal administrativo |
| `contratada` | Contratada |

As senhas aparecem na tela de login. Elas existem só para a demonstração em sala: fora dela, não use esses usuários (defeito D22, em aberto).

## Variáveis de ambiente

| Variável | Para que serve | Padrão |
| --- | --- | --- |
| `SECRET_KEY` | Chave das sessões e do CSRF | valor de desenvolvimento; troque fora da aula |
| `DATABASE_URL` | Endereço do banco | `os_ofb.db` na pasta do projeto |
| `COOKIE_SECURE` | `1` envia o cookie só por HTTPS | `0` |

O `config.py` lê essas variáveis do arquivo `.env`. Use o `.env.example` como modelo.

## Testes

```bash
pip install -r requirements-dev.txt
pytest --cov
```

São 95 testes. Eles usam um banco em memória, recriado a cada teste, e não tocam no `os_ofb.db`. O GitHub Actions roda os testes a cada push na `main` e a cada pull request (`.github/workflows/testes.yml`).

| Arquivo | Cobertura (linha e ramo) |
| --- | --- |
| `app.py` | 90% |
| `models.py` | 100% |
| `services.py` | 100% |
| `workflow.py` | 100% |
| Total | 93% |

A estratégia, as técnicas e a planilha de casos estão em [docs/05-qualidade-e-testes](docs/05-qualidade-e-testes/README.md). A maioria dos testes leva no nome o código da regra ou do defeito: `pytest -k rn01` roda os testes da RN-01 que têm esse código no nome. A ligação completa entre testes e regras está na [matriz de rastreabilidade](docs/01-jornada-evidenciada/02-matriz-de-rastreabilidade.md).

## Roteiro da demonstração

### A. As novidades da 2.0, com os dados do seed

O seed cria o cenário a partir da data de hoje: o contrato CT-002/2026 com R$ 95.000,00 comprometidos de R$ 100.000,00 e ordens em vários status, uma delas atrasada há 3 dias. O teste `test_roteiro_demo` executa estes passos.

1. Entre como `gestor`. O painel mostra **Atrasadas 1**. Clique no cartão: a lista já vem filtrada, com a OS-2026-001 marcada "Atrasada há 3 dias" (F3).
2. Abra **Contratos**: o CT-002/2026 mostra Comprometido R$ 95.000,00 e Saldo R$ 5.000,00 (F1).
3. Em **OS/OFB → Nova OS/OFB**, escolha o CT-002/2026 e tente R$ 6.000,00: aparece "Valor excede o saldo de R$ 5.000,00." e nada é gravado. Com um prazo depois do fim da vigência, a emissão também é bloqueada (F1).
4. Numa janela anônima, entre como `fiscaltec`. **Minhas pendências** mostra 2 ordens. Abra a OS-2026-002, escreva a evidência e registre **Avaliação conforme**: a ordem vai para o fiscal administrativo, sai da lista e o contador cai para 1 (F2).

### B. A esteira completa, de "Emitida" a "Paga"

Em cada etapa, abra a ordem, escreva a evidência (no mínimo 5 letras) e clique na ação.

| # | Entre como | Status da ordem | Ação | Status seguinte |
| --- | --- | --- | --- | --- |
| 1 | `gestor` | — | Nova OS/OFB (dentro do saldo e da vigência) | Emitida |
| 2 | `contratada` | Emitida | Objeto entregue | Recebimento provisório |
| 3 | `fiscaltec` | Recebimento provisório | Recebimento provisório | Avaliação de qualidade |
| 4 | `fiscaltec` ou `fiscalreq` | Avaliação de qualidade | Avaliação conforme | Avaliação de aderência |
| 5 | `fiscaladm` | Avaliação de aderência | Aderente | Recebimento definitivo |
| 6 | `fiscaltec` ou `fiscalreq` | Recebimento definitivo | Recebimento definitivo | Glosa/sanção |
| 7 | `gestor` ou `fiscaladm` | Glosa/sanção | Glosa/sanção verificada | Faturamento |
| 8 | `gestor` | Faturamento | Faturamento autorizado | Nota fiscal |
| 9 | `contratada` | Nota fiscal | Nota fiscal registrada | Regularidades |
| 10 | `fiscaladm` | Regularidades | Regularidades comprovadas | Liquidação |
| 11 | `fiscaladm` | Liquidação | Pagamento registrado | Paga |

As três voltas da esteira:

- Em Avaliação de qualidade, **Não conformidade** leva a Demanda de correção. A contratada registra **Correção entregue** e a ordem volta para Recebimento provisório.
- Em Avaliação de aderência, **Não aderente** também leva a Demanda de correção.
- Em Regularidades, **Pendência documental** mantém a ordem em Regularidades até a documentação chegar.

Depois, como `gestor`, abra **Relatórios** e baixe o CSV. Como `admin` ou `gestor`, abra **Auditoria** para ver a trilha de cada ação.

## Estrutura do projeto

```text
os-ofb-ceub/
├── app.py            rotas, login e papéis (apresentação)
├── workflow.py       esteira: TRANSITIONS e acoes_permitidas (F2)
├── services.py       saldo, vigência, atraso, datas e reais (F1 e F3)
├── models.py         tabelas (SQLAlchemy)
├── forms.py          formulários e validação dos campos
├── dados_demo.py     cenário da apresentação, criado pelo seed
├── config.py         configurações lidas do .env
├── templates/ static/
├── tests/            95 testes (pytest)
├── docs/             a entrega, em pastas numeradas pelos 8 critérios do PI
└── .github/          pipeline e modelo de pull request
```

## Documentação

A entrega está em [docs/](docs/README.md), separada pelos oito critérios do Projeto Integrador. Cada pasta tem um `README.md` com a lista dos arquivos.

| Pasta | O que tem |
| --- | --- |
| [01 · Jornada evidenciada](docs/01-jornada-evidenciada/README.md) | linha do tempo com evidências e matriz de rastreabilidade |
| [02 · Processo e requisitos](docs/02-processo-e-requisitos/README.md) | BPMN, mapa de requisitos, histórias, backlog MoSCoW e modelo de desenvolvimento |
| [03 · Projeto do sistema](docs/03-projeto-do-sistema/README.md) | arquitetura, modelo de dados, UML e telas |
| [04 · Ambiente, implementação e versionamento](docs/04-ambiente-implementacao-e-versionamento/README.md) | tecnologias, instalação, estrutura do código, Git e GitHub |
| [05 · Qualidade e testes](docs/05-qualidade-e-testes/README.md) | plano e casos de teste, resultados, cobertura, pipeline e defeitos |
| [06 · Gerenciamento do projeto](docs/06-gerenciamento-do-projeto/README.md) | Kit A01 a A12 (planilha e texto), burndown e quadro Kanban |
| [07 · Sustentação e encerramento](docs/07-sustentacao-e-encerramento/README.md) | release, ADRs, roteiro de retomada, aceite, pendências e lições |
| [08 · Apresentação e defesa](docs/08-apresentacao-e-defesa/README.md) | slides, roteiro, divisão das falas, demonstração, perguntas e referências |
| [09 · Fichas do Caderno](docs/09-fichas-do-caderno/README.md) | Fichas 1 a 10, uma por arquivo |
| [10 · Checklist final](docs/10-checklist-final.md) | o que está concluído, parcial ou pendente |
| [CHANGELOG.md](CHANGELOG.md) | o que mudou em cada versão |

## Limitações conhecidas

- **Contratada sem vínculo com contrato (D08, parcial):** ela já não acessa Contratos nem Relatórios, mas vê ordens de todos os contratos, porque o sistema não liga usuário a contrato. Fica para a 3.0.
- **Sem segregação de funções (D21):** o admin pode executar todos os passos, inclusive os da contratada. Registrado como débito para a 3.0.
- **Credenciais de demonstração (D22):** chave secreta padrão no código e senhas na tela de login. Use sempre um `.env` com `SECRET_KEY` própria. Fica para a 2.1.
- **Abertos para a 2.1:** limite de login por IP (D09), auditoria de falhas de login (D10), clique duplo em "Registrar etapa" (D17), busca com `%` e acentos (D19) e verificação de integridade do Bootstrap (D20).
- **Regras da esteira:** depois de "Pendência documental", a ordem continua na fila do fiscal administrativo, embora quem precise agir seja a contratada; e ordem em correção ainda não tem prazo próprio. Os dois ficam para a 2.1.
- **SQLite:** suficiente para a disciplina, não para muitos usuários gravando ao mesmo tempo (ADR-001).
- **CT-001/2026:** o contrato de exemplo vence em 31/12/2026; depois disso ele não aceita ordem nova, como manda a RN-02. A demonstração usa o CT-002, com datas relativas a hoje.

## Como contribuir

Veja o [guia de Git](docs/04-ambiente-implementacao-e-versionamento/05-guia-git-passo-a-passo.md): o passo a passo de branch, commit, pull request e pipeline que o grupo usa.

## Uso de inteligência artificial

O plano de ensino da disciplina lista ferramentas de programação assistida por IA como recurso didático. Registramos aqui como ela foi usada neste projeto:

- **Ferramenta:** Claude Code (Anthropic), um assistente que lê o repositório, roda comandos e propõe mudanças no código.
- **Onde:** análise do código-base e levantamento dos 22 defeitos; rascunho do plano do projeto; código, testes e documentação da Release 2.0; o Kit de gestão (A01 a A12), o burndown e as fichas do Caderno, a partir do plano de 01/12; configuração do repositório e do pipeline.
- **Como:** o grupo escolheu o tema, definiu as regras e as prioridades e decidiu o que entrava em cada versão. A ferramenta executou as mudanças a partir da conta do GitHub do Vitor, um pull request por tarefa; por isso os commits de código estão nessa conta. As exceções são os commits de merge do PR #23 (conta do Matheus) e dos PRs #30, #31, #32 e #34 (conta do Gabriel), feitos pelo botão de merge do GitHub. O merge do PR #33 também saiu da conta do Gabriel, mas ficou fora do caminho que chega à `main`. Até 04/12, cada pull request precisava da aprovação de outro integrante; os merges sem aprovação (o PR #23 e os PRs #30 a #34) estão na lição L1 ([A12](docs/06-gerenciamento-do-projeto/A12-licoes-aprendidas.md)). Desde 04/12 o grupo usa só a conta do Vitor, e o merge acontece com os testes verdes no pipeline ([A10](docs/06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M06). Por decisão do grupo, os commits não levam coautoria de ferramenta; este registro existe para deixar o uso claro.
- **Responsabilidade:** cada integrante responde pela sua parte (ver "Quem sabe o quê" no [roteiro de retomada](docs/07-sustentacao-e-encerramento/03-roteiro-de-retomada.md)) e precisa saber explicá-la, porque a arguição é individual.

## Ver o banco com o DB Browser for SQLite

Baixe em https://sqlitebrowser.org/dl/ , abra `os_ofb.db`, aba *Browse Data*, tabela `user`.

## Segurança demonstrada

- Senhas com hash Werkzeug, sessões HttpOnly/SameSite, CSRF em formulários, autorização RBAC no servidor, limite simples de tentativas de login, validação de entrada, ORM contra injeção SQL e cabeçalhos CSP/X-Frame-Options.
- Em produção: defina `SECRET_KEY`, TLS, `COOKIE_SECURE=1`, banco gerenciado, logs centralizados, cofre de segredos, backup e monitoramento.

Assinatura acadêmica: CEUB · Professor Uender Amaral
