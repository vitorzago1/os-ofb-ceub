# Ficha 8 · Prontidão para release

**Ficha 8 de 10** · Tema: prontidão para release · Responsável: Vitor · Situação em 04/12/2026

*Como o sistema será publicado, observado e recuperado.*

| Elemento | Definição atual | Responsável | Evidência ou local |
| --- | --- | --- | --- |
| Ambiente de publicação | Máquina local com Python 3.12 (Windows, macOS ou Linux), servidor do Flask em `http://127.0.0.1:5000`. Não há publicação na nuvem nesta release (fora do escopo, como na Ficha 7 e no A01). | Vitor | README, [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md) |
| Versão e tag da release | `v2.0.0-rc1` marcada na `main` ao fim da It2; `v2.0.0` depois do teste de retomada, as duas em 04/12. Nas duas, o check do PR (#35 e #36) estava verde antes do merge, e o pipeline da `main` terminou verde logo depois da tag (22 s depois na rc1 e 1 min 16 s depois na `v2.0.0`). Tags anotadas, com mensagem. Versionamento semântico. | Vitor | GitHub Releases, `CHANGELOG.md`, `GET /health` |
| Configurações e segredos | Variáveis no `.env` (fora do Git), com modelo no `.env.example`, lidas pelo `config.py`. Risco aberto: chave padrão e senhas de demonstração no código (D22). | Vitor | `.env.example`, `config.py`, issue #22 |
| Banco e dados iniciais | SQLite num arquivo (`os_ofb.db`). O comando `flask --app app seed` cria as tabelas, os usuários e o cenário da demonstração, e pode rodar de novo sem duplicar nada. O esquema é igual ao da `v1.0.0`. | Matheus (cenário), Vitor (comando) | `dados_demo.py`, [roteiro de retomada, seção 4](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md) |
| Pipeline de implantação | O GitHub Actions instala tudo do zero em Python 3.12 e roda os 95 testes com cobertura a cada push na `main` e a cada pull request. A publicação em si é manual, pelos passos do README. | Vitor | `.github/workflows/testes.yml`, aba Actions |
| Log e verificação de saúde | `GET /health` confere o sistema e o banco (responde 200 ou 503). Erros 500 vão para o log do terminal, e o usuário vê uma tela própria. Trilha de auditoria no menu Auditoria. | Vitor | `app.py`, `test_health_*` |
| Rollback e recuperação | Voltar para a tag anterior (`git checkout v2.0.0-rc1` ou `v1.0.0`); o mesmo banco funciona nas duas. O backup é a cópia do `os_ofb.db` com o sistema parado. | Vitor | [roteiro de retomada, seção 7](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md) |
| Riscos conhecidos | D22 (configuração), D08 parcial, D21, SQLite com um gravador por vez, fuso fixo UTC−3 e vigência do CT-001 até 31/12/2026. | Vitor e Gabriel | [roteiro de retomada, seção 8](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md); issues abertas |

**Roteiro mínimo para publicar o sistema:**

1. Conferir que o pipeline do último commit da `main` está verde. Esperar ele terminar antes de criar a tag: na rc1 e na `v2.0.0`, a tag saiu antes do fim do pipeline da `main` (ele terminou verde logo depois).
2. Criar a tag anotada (`git tag -a v2.0.0 -m "Release 2.0"` e `git push origin v2.0.0`) e publicar a release no GitHub com as notas tiradas do CHANGELOG.
3. Na máquina de destino: clonar na tag, criar a `.venv` com Python 3.12, instalar o `requirements.txt`, criar o `.env` com uma `SECRET_KEY` nova e rodar `flask --app app seed`.
4. Subir com `flask --app app run` e conferir o `GET /health`.
5. Entrar como gestor e conferir o painel.

**Critério para declarar a release disponível:** pipeline verde na `main`; tag e notas publicadas; `test_roteiro_demo` passando (a demonstração funciona com os dados do seed); e o teste de retomada numa máquina limpa, só com o README, sem ajuda falada. Os três primeiros valem para a `v2.0.0-rc1`; o teste de retomada transforma a rc1 na `v2.0.0`.

O plano era que o teste de retomada fosse feito por outra equipe. Em 04/12 ele foi feito pela ferramenta de IA, num clone novo e com o cache do pip vazio, e não por outra equipe ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M08). O teste passou, e a rc1 virou a `v2.0.0` ([roteiro de retomada, seção 9](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#9-teste-de-retomada)). Essa evidência é mais fraca do que o Caderno pede; se der tempo até a defesa, o teste é repetido com um colega de outra equipe.

Referência: SOMMERVILLE (2018), cap. 25 — Gerenciamento de configuração; cap. 9 — Evolução de software. HUMBLE e FARLEY (2010), entrega contínua.
