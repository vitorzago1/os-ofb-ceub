# Tecnologias usadas

As versões abaixo foram tiradas dos próprios arquivos do repositório: `.python-version`, `requirements.txt`, `requirements-dev.txt`, `pyproject.toml` e `.github/workflows/testes.yml`.

A base (Flask, SQLAlchemy, SQLite) veio do código-base do professor, a tag `v1.0.0`. A Release 2.0 manteve essa base de propósito: o [ADR-001](../07-sustentacao-e-encerramento/02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md) descartou trocar de framework ou de banco no meio do ciclo.

## Linguagem e execução

| Tecnologia | Versão | Para que serve | Por que essa |
| --- | --- | --- | --- |
| Python | 3.12 (`.python-version`) | linguagem do sistema e dos testes | O Python 3.9 que vem no macOS usa LibreSSL, não tem `scrypt` e o sistema não sobe (defeito D01). A mesma versão roda nas máquinas e no pipeline. |
| Flask | 3.0.3 | framework web: rotas, sessões e respostas | veio do código-base; mantido pelo ADR-001 |
| Werkzeug | 3.1.9 | base do Flask; servidor de desenvolvimento e hash de senha (`generate_password_hash`) | dependência do Flask, usada também no `models.py` para não guardar senha em texto puro |
| Jinja2 | 3.1.6 | monta as telas a partir dos arquivos de `templates/` | dependência do Flask |
| Flask-SQLAlchemy | 3.1.1 | liga o Flask ao SQLAlchemy | veio do código-base |
| SQLAlchemy | 2.0.58 | ORM: as classes do `models.py` viram tabelas, sem escrever SQL à mão | linha 2.0, a suportada pelo Flask-SQLAlchemy 3.1 (CHANGELOG); o ORM também protege contra injeção SQL |
| SQLite | a que vem com o Python (sem versão fixada no projeto) | banco de dados num arquivo só, o `os_ofb.db` | não precisa de servidor de banco em cada máquina nem no pipeline (ADR-001) |
| Flask-Login | 0.6.3 | login, sessão do usuário e `@login_required` | veio do código-base |
| Flask-WTF | 1.2.1 | formulários com proteção CSRF | veio do código-base |
| WTForms | 3.1.2 | campos e validação dos formulários (`forms.py`) | veio do código-base |
| python-dotenv | 1.2.4 | o `config.py` lê as variáveis do arquivo `.env` | entrou no PR #23; antes, as variáveis só podiam ser definidas no próprio terminal |
| Bootstrap | 5.3.3, carregado de um CDN em `templates/base.html` | aparência das telas, menu e tabelas | veio do código-base; o arquivo não tem verificação de integridade (defeito D20, aberto) |

Outras dependências indiretas, também com versão fixa no `requirements.txt`: blinker 1.9.0, click 8.5.1, itsdangerous 2.2.0, MarkupSafe 3.0.4, typing_extensions 4.16.0 e greenlet 3.5.6 (só em alguns processadores). O email-validator 2.2.0, com dnspython 2.9.2 e idna 3.20, veio do código-base; o `forms.py` atual não usa validação de e-mail.

**Por que todas as versões são fixas, até as indiretas:** para o ambiente ser igual em qualquer máquina. Antes, o ambiente mudava conforme a máquina (defeito D07, corrigido no PR #23).

## Testes e qualidade

Ficam no `requirements-dev.txt`, separados do que o sistema precisa para rodar.

| Tecnologia | Versão | Para que serve |
| --- | --- | --- |
| pytest | 8.3.2 | roda os 95 testes automatizados da pasta `tests/` |
| pytest-cov | 7.1.0 | liga a medição de cobertura ao pytest (`pytest --cov`) |
| coverage | 7.18.0 | mede a cobertura de linhas e de ramos (`branch = true` no `pyproject.toml`) |
| ruff | 0.17.6 | confere o estilo e formata o código; regras e tamanho de linha (100) no `pyproject.toml`. Usado só na máquina: saiu do pipeline no PR #24 (M02) |

Também entram, como dependências do pytest: iniconfig 2.3.1, packaging 26.4 e pluggy 1.7.0.

## Versionamento e pipeline

| Tecnologia | Versão | Para que serve |
| --- | --- | --- |
| Git | não fixada | histórico de mudanças, branches e tags |
| GitHub | repositório público `vitorzago1/os-ofb-ceub` | pull requests, issues dos defeitos e das histórias, releases |
| GitHub Actions | `ubuntu-latest`, `actions/checkout@v4`, `actions/setup-python@v5`, `actions/upload-artifact@v4` | pipeline `testes.yml`: a cada push na `main` e a cada pull request, instala o projeto do zero com o Python do `.python-version`, roda `pytest --cov` e publica o relatório de cobertura |

Como o grupo usa o Git e o GitHub está em [04-git-e-github.md](04-git-e-github.md).

## Documentação e apoio

| Ferramenta | Para que serve |
| --- | --- |
| Markdown | todos os documentos da pasta `docs/`, lidos direto no GitHub |
| Mermaid | diagramas de arquitetura, modelo de dados e UML, escritos como texto; o GitHub desenha na página (ver [03-projeto-do-sistema](../03-projeto-do-sistema/README.md)) |
| DB Browser for SQLite | opcional, para abrir o `os_ofb.db` e ver as tabelas (README) |
| Claude Code (Anthropic) | ferramenta de IA que executou as mudanças de código, testes e documentação, pela conta do GitHub do Vitor ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M03). O uso está declarado no README. |

O [guia de Git](05-guia-git-passo-a-passo.md) indica o VS Code para editar os arquivos e resolver conflitos.
