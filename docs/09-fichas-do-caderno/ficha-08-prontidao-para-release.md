# Ficha 8: prontidão para release

Como o sistema é publicado, observado e recuperado. Responsável: Vitor (qualidade, ambiente e release).

| Elemento | Definição atual | Responsável | Evidência ou local |
| --- | --- | --- | --- |
| Ambiente de publicação | Máquina local com Python 3.12 (Windows, macOS ou Linux), servidor do Flask em `http://127.0.0.1:5000`. Não há publicação na nuvem nesta release (item Could, fora do escopo). | Vitor | README, `docs/retomada.md` |
| Versão e tag da release | `v2.0.0-rc1` marcada na main com o pipeline verde ao fim da It2; `v2.0.0` depois do teste de retomada. Versionamento semântico. | Vitor | GitHub Releases, `CHANGELOG.md`, `GET /health` |
| Configurações e segredos | Variáveis no `.env` (fora do Git), modelo no `.env.example`, lidas pelo `config.py`. Risco aberto: chave padrão e senhas de demonstração no código (D22). | Vitor | `.env.example`, `config.py`, issue #22 |
| Banco e dados iniciais | SQLite num arquivo (`os_ofb.db`). `flask --app app seed` cria as tabelas, os usuários e o cenário da demonstração; pode rodar de novo sem duplicar. Esquema igual ao da `v1.0.0`. | Matheus (cenário), Vitor (comando) | `dados_demo.py`, `docs/retomada.md` |
| Pipeline de implantação | GitHub Actions instala do zero em Python 3.12 e roda os 95 testes com cobertura a cada push e pull request. A publicação em si é manual, pelos passos do README. | Vitor | `.github/workflows/testes.yml`, aba Actions |
| Log e verificação de saúde | `GET /health` confere o sistema e o banco (200 ou 503). Erros 500 vão para o log do terminal; o usuário vê uma tela própria. Trilha de auditoria no menu Auditoria. | Vitor | `app.py`, `test_health_*` |
| Rollback e recuperação | Voltar para a tag anterior (`git checkout v2.0.0-rc1` ou `v1.0.0`); o mesmo banco funciona nas duas. Backup é a cópia do `os_ofb.db` com o sistema parado. | Vitor | `docs/retomada.md`, seção 7 |
| Riscos conhecidos | D22 (configuração), D08 parcial, D21, SQLite com um gravador por vez, fuso fixo UTC−3, vigência do CT-001 até 31/12/2026. | Vitor e Gabriel | `docs/retomada.md`, seção 8; issues abertas |

**Roteiro mínimo para publicar o sistema:**

1. Conferir que o pipeline do último commit da main está verde.
2. Criar a tag (`git tag v2.0.0` e `git push origin v2.0.0`) e publicar a release no GitHub com as notas tiradas do CHANGELOG.
3. Na máquina de destino: clonar na tag, criar a `.venv` com Python 3.12, instalar o `requirements.txt`, criar o `.env` com uma `SECRET_KEY` nova e rodar `flask --app app seed`.
4. Subir com `flask --app app run` e conferir `GET /health`.
5. Entrar como gestor e conferir o painel.

**Critério para declarar a release disponível:** pipeline verde na main; tag e notas publicadas; `test_roteiro_demo` passando (a demonstração funciona com os dados do seed); e o teste de retomada feito por outra equipe numa máquina limpa, só com o README, sem ajuda falada. Os três primeiros valem para a `v2.0.0-rc1`; o teste de retomada transforma a rc1 na `v2.0.0`.

Referência: SOMMERVILLE (2018), cap. 25 (Gerenciamento de configuração) e cap. 9 (Evolução de software); HUMBLE e FARLEY (2010), entrega contínua.
