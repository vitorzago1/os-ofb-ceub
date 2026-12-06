# Tecnologias

A base do sistema (Python, Flask e SQLite) veio do código do professor, e a gente manteve. A gente não quis trocar de framework nem de banco no meio do ciclo, e essa decisão está no [ADR-001](../07-sustentacao-e-encerramento/02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md).

Todas as versões ficam fixas no `requirements.txt`, no `requirements-dev.txt` e no `.python-version`. Assim o ambiente sai igual em qualquer máquina e no pipeline.

- Python 3.12: a linguagem do sistema e dos testes. O 3.9 que vem no Mac não tem o `scrypt`, e com ele o sistema não sobe.
- Flask 3.0: o framework web, com as rotas, o login (Flask-Login) e os formulários com proteção CSRF (Flask-WTF).
- SQLAlchemy 2.0 e SQLite: as classes do `models.py` viram tabelas, guardadas num arquivo só, o `os_ofb.db`, sem precisar instalar um servidor de banco.
- Bootstrap 5.3: a aparência das telas, carregado de um CDN.
- pytest e pytest-cov: rodam os testes automatizados e medem a cobertura.
- Git e GitHub: o histórico, as branches, os pull requests, as issues dos defeitos e as releases.
- GitHub Actions: roda os testes sozinho a cada pull request e a cada push na `main`.
- VS Code: o editor que o guia de Git indica para mexer nos arquivos e resolver conflitos.
- Claude Code: a ferramenta de IA que ajudou a escrever o código, os testes e os textos, pela conta do Vitor no GitHub.

Também usamos o ruff para conferir o estilo do código na máquina (ele saiu do pipeline para simplificar) e o python-dotenv para o `config.py` ler o arquivo `.env`.
