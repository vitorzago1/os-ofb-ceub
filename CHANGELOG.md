# Changelog

Formato baseado no Keep a Changelog. As versões seguem o versionamento semântico (SemVer).

## [Não lançado]

### Adicionado

- Pipeline de testes no GitHub Actions (`.github/workflows/testes.yml`), com ruff, testes, cobertura e relatório publicado.
- Comando `flask --app app seed` para criar o banco e os dados de demonstração.
- `.python-version`, `.gitignore`, `.env.example`, `requirements-dev.txt` e `pyproject.toml`.
- Templates de pull request e de defeito.
- Testes do ambiente (`tests/test_ambiente.py`).

### Alterado

- Código formatado com o ruff, sem mudar comportamento.
- `requirements.txt` com todas as versões fixadas, inclusive as indiretas, e sem as ferramentas de teste.
- SQLAlchemy fixado na linha 2.0, a suportada pelo Flask-SQLAlchemy 3.1.
- `config.py` lê o arquivo `.env` com o python-dotenv.

### Corrigido

- D01: o projeto passa a exigir Python 3.12, que tem `scrypt`.
- D02: o seed não roda mais na importação do `app.py`; os testes usam banco em memória, recriado a cada teste.
- D07: ambiente reproduzível, com versões fixadas, `.python-version` e `.gitignore`.

## [1.0.0] - 2026-12-01

- Código-base OS_OFB_CEUB entregue pelo professor, usado como linha de base.
