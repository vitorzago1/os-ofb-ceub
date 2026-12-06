# Instalação e execução

Como subir o OS/OFB do zero numa máquina nova. São os mesmos passos do [README](../../README.md), juntos num lugar só e com o que fazer quando algo dá errado.

## 1. O que precisa estar instalado

- **Python 3.12**, a versão fixada em `.python-version`. O Python 3.9 que vem no macOS usa LibreSSL, não tem `scrypt` e o sistema não sobe (defeito D01). Instale o 3.12 pelo python.org ou pelo Homebrew.
- **Git.**

## 2. Baixar o código

```bash
git clone https://github.com/vitorzago1/os-ofb-ceub.git
cd os-ofb-ceub
```

## 3. Criar o ambiente e subir o sistema

Os comandos criam um ambiente virtual (`.venv`), instalam as dependências com as versões fixadas, criam o `.env` a partir do modelo e sobem o sistema.

**Windows (PowerShell):**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python app.py
```

**Linux, WSL2 ou macOS:**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

O `python app.py` faz duas coisas: prepara o banco (tabelas, usuários e dados de demonstração) e sobe o sistema.

## 4. Abrir no navegador

Espere o terminal mostrar `Running on http://127.0.0.1:5000` e abra **`http://127.0.0.1:5000`**.

No macOS, use esse endereço, e não `localhost:5000`. O Receptor AirPlay do macOS também usa a porta 5000 e responde 403 em `localhost`, e também em `127.0.0.1` enquanto o sistema ainda não subiu. Por isso é preciso esperar o `Running on`. Para usar outra porta, suba com `flask --app app run --port 5001`.

Para conferir se o sistema e o banco estão no ar, abra `http://127.0.0.1:5000/health`. A resposta esperada é `{"banco":"ok","status":"ok","versao":"2.0.0"}`; essa rota não pede login.

## 5. Preparar o banco sem subir o servidor (comando `seed`)

```bash
flask --app app seed
flask --app app run
```

O primeiro comando só prepara o banco; o segundo sobe o sistema. O `seed`:

- cria as tabelas no arquivo `os_ofb.db`;
- cria os 6 usuários de demonstração, um por papel;
- cria o contrato CT-001/2026 e o cenário da apresentação, com datas calculadas a partir do dia em que o comando roda: o contrato CT-002/2026 com R$ 95.000,00 comprometidos de R$ 100.000,00, uma OS atrasada há 3 dias e ordens em vários status.

Rodar o `seed` de novo não duplica nada: os usuários só são criados se o banco não tiver nenhum, e o cenário só se não houver nenhuma ordem. Para começar do zero, pare o sistema, apague o arquivo `os_ofb.db` e rode o `seed` de novo.

## 6. Entrar no sistema

Os 6 usuários de demonstração e os papéis estão no [README, seção "Usuários de demonstração"](../../README.md#usuários-de-demonstração). As senhas aparecem na própria tela de login, em "Credenciais para demonstração". Elas existem só para a demonstração em sala: fora dela, não use esses usuários (defeito D22, em aberto).

## 7. Variáveis de ambiente

O `config.py` lê estas variáveis do arquivo `.env`. Use o `.env.example` como modelo; o `.env` nunca vai para o GitHub (está no `.gitignore`).

| Variável | Para que serve | Padrão |
| --- | --- | --- |
| `SECRET_KEY` | chave das sessões e do CSRF | valor de desenvolvimento; troque fora da aula |
| `DATABASE_URL` | endereço do banco | `os_ofb.db` na pasta do projeto |
| `COOKIE_SECURE` | `1` envia o cookie só por HTTPS | `0` |

Para gerar uma `SECRET_KEY`:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## 8. Rodar os testes

```bash
pip install -r requirements-dev.txt
pytest --cov
```

São 95 testes, com 93% de cobertura. Eles usam um banco em memória, recriado a cada teste, e não tocam no `os_ofb.db`. A maioria dos testes leva no nome o código da regra ou do defeito: `pytest -k rn01` roda os testes da RN-01 que têm esse código no nome. A ligação completa entre testes e regras está na [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md). O GitHub Actions roda os mesmos testes a cada push na `main` e a cada pull request.

## 9. Quando algo dá errado

| O que aparece | Causa | O que fazer |
| --- | --- | --- |
| 403 ao abrir `localhost:5000` no macOS | o Receptor AirPlay usa a porta 5000 | abrir `http://127.0.0.1:5000` depois do `Running on`, ou subir com `flask --app app run --port 5001` |
| o sistema não sobe, com erro de `scrypt` | Python 3.9 do macOS (D01) | instalar o Python 3.12 e criar a `.venv` de novo com ele |
| "Muitas tentativas" (erro 429) no login | 5 tentativas erradas em 5 minutos bloqueiam o endereço | esperar alguns minutos e tentar de novo |
| dados de teste demais ou banco estragado | — | parar o sistema, apagar o `os_ofb.db` e rodar `flask --app app seed` |

O [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md) traz o resto: como voltar para uma versão anterior, backup do banco e os riscos conhecidos.

## Estes passos já foram testados do zero

Em 04/12/2026, o teste de retomada subiu o sistema num clone novo seguindo só o README, com estes mesmos passos: o sistema ficou no ar em 14 segundos, o `/health` respondeu ok, o roteiro A da demonstração passou no navegador e os 95 testes passaram, com 93% de cobertura. O teste foi feito pela ferramenta de IA (Claude Code), pela conta do Vitor, e **não por uma pessoa de outra equipe** ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M08). Por isso ele mostra que o README basta para subir o sistema, mas não que alguém de fora entende o projeto sem ajuda. O registro completo está na seção 9 do [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md).
