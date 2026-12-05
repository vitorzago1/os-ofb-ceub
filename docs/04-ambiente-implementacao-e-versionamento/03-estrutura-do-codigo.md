# Estrutura do código

Os arquivos que estão no Git (`git ls-files`), o papel de cada um e o caminho que um pedido faz dentro do sistema. A divisão em camadas está explicada na [arquitetura](../03-projeto-do-sistema/01-arquitetura.md).

## Árvore de arquivos

```text
os-ofb-ceub/
├── .github/
│   ├── ISSUE_TEMPLATE/defeito.md
│   ├── pull_request_template.md
│   └── workflows/testes.yml
├── docs/                  a entrega, em pastas numeradas pelos critérios do PI
├── static/
│   └── style.css
├── templates/             11 telas em Jinja2
├── tests/                 9 arquivos, 95 testes
├── .env.example
├── .gitignore
├── .python-version
├── CHANGELOG.md
├── README.md
├── app.py
├── config.py
├── dados_demo.py
├── forms.py
├── models.py
├── pyproject.toml
├── requirements-dev.txt
├── requirements.txt
├── services.py
└── workflow.py
```

Ficam fora do Git, pelo `.gitignore`: a pasta `.venv/`, o arquivo `.env` (com a chave secreta), o banco `os_ofb.db` e os arquivos gerados pelos testes e pelo ruff.

## Código do sistema

| Arquivo | Camada | O que faz |
| --- | --- | --- |
| `app.py` | apresentação | cria o app Flask, define as rotas, o login, a checagem de papel (`roles`), o registro de auditoria (`audit`), as telas de erro, a rota `/health` e o comando `seed` |
| `forms.py` | apresentação | os 4 formulários (login, contrato, OS/OFB e etapa da esteira) e as validações de campo, como valor em reais (D04) e texto sem espaços sobrando (D05, D13) |
| `services.py` | regras de negócio | saldo e vigência (F1, RN-01 a RN-03), atraso (F3, RN-05), data de hoje e hora no horário de Brasília (D11), valores em reais (D12) e célula segura no CSV (D16) |
| `workflow.py` | regras de negócio | a esteira: o `TRANSITIONS` (quem pode fazer o quê em cada status), a função `acoes_permitidas` (F2, RN-04) e os nomes por extenso de status, papéis e ações (D12) |
| `models.py` | dados | as 5 tabelas em SQLAlchemy: `User`, `Contract`, `ServiceOrder`, `WorkflowEvent` e `AuditLog` |
| `config.py` | configuração | lê o `.env` e monta as configurações: chave secreta, endereço do banco e cookies |
| `dados_demo.py` | apoio | cria o cenário da apresentação a partir da data de hoje; é chamado pelo `seed` |

## Telas (`templates/` e `static/`)

| Arquivo | Tela |
| --- | --- |
| `templates/base.html` | moldura de todas as telas: menu, contador de "Minhas pendências", mensagens e rodapé; carrega o Bootstrap |
| `templates/login.html` | entrada no sistema, com as credenciais de demonstração |
| `templates/dashboard.html` | painel: quantidade, valor emitido e os cartões Atrasadas (F3), Em correção e Pagas |
| `templates/contracts.html` | lista de contratos com Comprometido e Saldo (F1) |
| `templates/form.html` | formulário usado para cadastrar e editar contrato e para emitir OS/OFB |
| `templates/orders.html` | lista de OS/OFB com busca, filtro de status, filtro "Só atrasadas" e selo de atraso (F3) |
| `templates/order_detail.html` | detalhe da ordem, registro da próxima etapa e trilha do processo |
| `templates/pendencias.html` | Minhas pendências (F2); para o admin, "Todas em aberto" |
| `templates/reports.html` | resumo por status e botão para baixar o CSV |
| `templates/audit.html` | trilha de auditoria (admin e gestor) |
| `templates/error.html` | tela de erro do sistema (400, 403, 404, 429 e 500) |
| `static/style.css` | cores e ajustes visuais por cima do Bootstrap |

## Testes (`tests/`)

| Arquivo | Testes | O que confere |
| --- | --- | --- |
| `conftest.py` | — | prepara os testes: banco em memória, limpo e preenchido pelo `seed` a cada teste; navegador de teste já logado no papel pedido; contrato e ordens de teste |
| `test_ambiente.py` | 7 | o ambiente: Python com `scrypt` (D01), senha guardada como hash, banco em memória, `seed` repetível (D02) e a rota `/health` |
| `test_app.py` | 3 | os 3 testes originais do código-base: tela de login, redirecionamento e painel |
| `test_caracterizacao.py` | 14 | a esteira como funcionava antes da refatoração: fluxo completo, as três voltas e a matriz papel × status |
| `test_defeitos.py` | 27 | os defeitos corrigidos na 2.0; cada teste falhava antes da correção |
| `test_f1_saldo_vigencia.py` | 17 | F1: RN-01, RN-02 e RN-03 |
| `test_f2_pendencias.py` | 15 | F2: RN-04 e o D08 em parte |
| `test_f3_atraso.py` | 11 | F3: RN-05 e o D18 |
| `test_roteiro_demo.py` | 1 | o roteiro da demonstração inteiro, passo a passo |

Os números contam cada caso dos testes parametrizados; o total é 95.

## Configuração e ambiente

| Arquivo | Para que serve |
| --- | --- |
| `.python-version` | fixa o Python 3.12, usado também pelo pipeline |
| `requirements.txt` | dependências para rodar o sistema, todas com versão fixa |
| `requirements-dev.txt` | o `requirements.txt` mais as ferramentas de teste (pytest, pytest-cov, coverage, ruff) |
| `pyproject.toml` | configurações do ruff, do pytest e da cobertura (com ramos) |
| `.env.example` | modelo do `.env`, com as 3 variáveis de ambiente |
| `.gitignore` | o que não vai para o Git |

## GitHub (`.github/`)

| Arquivo | Para que serve |
| --- | --- |
| `workflows/testes.yml` | o pipeline do GitHub Actions: instala tudo e roda `pytest --cov` a cada push na `main` e a cada pull request |
| `pull_request_template.md` | modelo de PR com 3 linhas: o que mudou, como testei e pipeline |
| `ISSUE_TEMPLATE/defeito.md` | modelo de issue para defeito: obtido → esperado, como reproduzir, evidência, severidade, módulo, correção e teste |

## Documentação

| Arquivo ou pasta | O que tem |
| --- | --- |
| `README.md` | o que é o sistema, como rodar, usuários, testes, roteiro da demonstração, limitações e uso de IA |
| `CHANGELOG.md` | o que mudou em cada versão (`1.0.0`, `2.0.0-rc1`, `2.0.0`) |
| `docs/` | a entrega, em pastas de `01-jornada-evidenciada` a `08-apresentacao-e-defesa`, mais `09-fichas-do-caderno` e `10-checklist-final.md` |

## O caminho de um pedido

Um pedido que grava dados segue esta ordem: **rota → formulário → regra → modelo → tela**. Um pedido que só mostra dados pula o formulário e a gravação.

1. **Rota (`app.py`).** O Flask escolhe a função pela URL. `@login_required` manda para o login quem não entrou, e `@roles(...)` devolve 403 para o papel que não pode usar a rota.
2. **Formulário (`forms.py`).** Se o pedido envia dados, `validate_on_submit()` confere o formato dos campos e o token CSRF.
3. **Regra (`services.py` ou `workflow.py`).** A rota pergunta à regra se pode fazer a ação. A regra só devolve a resposta; não grava nada.
4. **Modelo (`models.py`).** Se pode, a rota grava pelo SQLAlchemy e registra a auditoria (`audit`) no mesmo `commit`.
5. **Tela (`templates/`).** A rota devolve a tela ou redireciona para outra, com a mensagem de sucesso ou de erro.

Em toda tela, o `app.py` também entrega ao template a data de hoje e, para quem entrou, o número de pendências do menu. E acrescenta em toda resposta os cabeçalhos de segurança (CSP e X-Frame-Options, entre outros).

### Exemplo 1: emitir uma OS/OFB (F1)

`POST /orders/new` → `order_new` (só admin e gestor) → `OrderForm` confere o valor e as datas → `services.validar_emissao(contrato, valor, prazo, hoje_brasilia())` confere saldo e vigência e `numero_em_uso` confere se o número já existe → se não há erro, grava `ServiceOrder`, `WorkflowEvent` "emitir" e `AuditLog` "CREATE" → abre a ordem com "OS/OFB emitida.". Se há erro, o formulário volta com o aviso e nada é gravado. O desenho completo está no [diagrama de sequência](../03-projeto-do-sistema/05-uml-sequencia.md).

### Exemplo 2: registrar uma etapa da esteira

`POST /orders/<id>/transition` → `transition` → `workflow.acoes_permitidas(status, papel)` dá as ações que aquele papel pode executar no status atual, e o `TransitionForm` só aceita uma delas, com a evidência (no mínimo 5 letras) → se a ação não está na lista ou a evidência é curta, nada muda e aparece "Etapa inválida ou evidência insuficiente." → se está tudo certo, muda o status, grava o `WorkflowEvent` e o `AuditLog` "TRANSITION" e volta para a ordem com "Etapa registrada com trilha de auditoria.".

### Exemplo 3: Minhas pendências (F2 e F3)

`GET /pendencias` → `pendencias` → `pendencias_do_papel(papel)` pega as ordens que não estão pagas e fica só com as que têm ação para o papel em `acoes_permitidas` → ordena com as atrasadas primeiro (`services.esta_atrasada`) e depois pelo prazo mais próximo → `pendencias.html`. Não há formulário nem gravação: é só leitura.

## Rotas

| Rota | Método | Quem acessa | O que faz |
| --- | --- | --- | --- |
| `/health` | GET | qualquer um, sem login | diz se o sistema e o banco estão no ar e a versão |
| `/login` | GET, POST | qualquer um | entrada; 5 tentativas erradas em 5 minutos bloqueiam o endereço (429) |
| `/logout` | POST | quem entrou | saída |
| `/` | GET | quem entrou | painel |
| `/contracts` | GET | todos, menos a contratada | lista de contratos com saldo |
| `/contracts/new` | GET, POST | admin e gestor | cadastro de contrato |
| `/contracts/<id>/edit` | GET, POST | admin e gestor | edição de contrato (RN-03) |
| `/orders` | GET | quem entrou | lista de OS/OFB, com busca e filtros (`q`, `status`, `atrasadas=1`) |
| `/orders/new` | GET, POST | admin e gestor | emissão de OS/OFB (F1) |
| `/orders/<id>` | GET | quem entrou | detalhe da ordem e trilha |
| `/orders/<id>/transition` | POST | o papel que tem ação no status atual | registra a próxima etapa |
| `/pendencias` | GET | quem entrou | Minhas pendências (F2) |
| `/reports` | GET | todos, menos a contratada | resumo por status |
| `/reports/orders.csv` | GET | todos, menos a contratada | CSV das ordens |
| `/audit` | GET | admin e gestor | trilha de auditoria (últimos 200 registros) |
