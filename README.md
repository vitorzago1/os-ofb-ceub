# OS/OFB Lab

Aplicação didática completa para demonstrar arquitetura em camadas, autenticação, autorização por papéis, CRUD, persistência SQLite, workflow OS/OFB, trilha de auditoria, pesquisa e relatórios.

![Testes](https://github.com/vitorzago1/os-ofb-ceub/actions/workflows/testes.yml/badge.svg)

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

Acesse `http://127.0.0.1:5000`. Na primeira execução, o `python app.py` cria o banco e os dados de demonstração. Para só preparar o banco, sem subir o servidor, use `flask --app app seed`.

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

Os testes usam um banco em memória, recriado a cada teste, e não tocam no `os_ofb.db`. O GitHub Actions roda os testes a cada push e a cada pull request (`.github/workflows/testes.yml`).

## Como contribuir

Veja o [GUIA_GIT.md](GUIA_GIT.md): o passo a passo de branch, commit, pull request e aprovação que o grupo usa.

## Ver o banco com o DB Browser for SQLite

Baixe em https://sqlitebrowser.org/dl/ , abra `os_ofb.db`, aba *Browse Data*, tabela `user`.

## Roteiro da demonstração

1. Entre como `gestor`, cadastre um contrato e emita uma OS.
2. Entre como `contratada`, registre a entrega.
3. Entre como `fiscaltec`, faça o recebimento provisório e avalie a qualidade.
4. Use `fiscaladm` para aderência, regularidades e liquidação.
5. Simule não conformidade e o ciclo de correção.
6. Abra Relatórios e exporte CSV.
7. Entre como `admin` para inspecionar a trilha de auditoria.

## Segurança demonstrada

- Senhas com hash Werkzeug, sessões HttpOnly/SameSite, CSRF em formulários, autorização RBAC no servidor, limite simples de tentativas de login, validação de entrada, ORM contra injeção SQL e cabeçalhos CSP/X-Frame-Options.
- Em produção: defina `SECRET_KEY`, TLS, `COOKIE_SECURE=1`, banco gerenciado, logs centralizados, cofre de segredos, backup e monitoramento.

Assinatura acadêmica: CEUB · Professor Uender Amaral
