# Ficha 8 · Prontidão para release

Responsável: Vitor. Preenchida em 04/12/2026.

| Elemento | Definição atual | Responsável | Evidência ou local |
| --- | --- | --- | --- |
| Ambiente de publicação | máquina local com Python 3.12, em `http://127.0.0.1:5000`; publicar na nuvem ficou fora do escopo | Vitor | README |
| Versão e tag | `v2.0.0-rc1` e `v2.0.0`, as duas em 04/12, tags anotadas e versionamento semântico | Vitor | Releases no GitHub, CHANGELOG |
| Configurações e segredos | variáveis no `.env` (fora do Git), com modelo no `.env.example`; risco aberto da chave padrão | Vitor | `.env.example`, issue #22 |
| Banco e dados iniciais | SQLite num arquivo; o seed cria tabelas, usuários e o cenário da demonstração sem duplicar nada | Matheus e Vitor | `dados_demo.py` |
| Pipeline | GitHub Actions instala do zero e roda os testes com cobertura em todo push na `main` e em todo PR; a publicação em si é manual | Vitor | aba Actions |
| Log e saúde | `/health` confere o banco (200 ou 503); erro 500 vai para o log do terminal | Vitor | `app.py` |
| Rollback | voltar para a tag anterior; o mesmo banco funciona nas duas versões; backup é a cópia do `os_ofb.db` | Vitor | [roteiro de retomada](../07-sustentacao-e-encerramento/01-roteiro-de-retomada.md) |
| Riscos conhecidos | chave padrão, contratada sem vínculo com contrato, admin faz tudo, SQLite e fuso fixo | Vitor e Gabriel | roteiro de retomada, issues abertas |

Roteiro mínimo para publicar:

1. Conferir que o pipeline do último commit da `main` está verde e esperar ele terminar antes de criar a tag (na rc1 e na `v2.0.0` a tag saiu antes do fim do pipeline, que terminou verde logo depois).
2. Criar a tag anotada, mandar para o GitHub e publicar a release com as notas do CHANGELOG.
3. Na máquina de destino: clonar na tag, criar a `.venv` com Python 3.12, instalar o `requirements.txt`, criar o `.env` com uma `SECRET_KEY` nova e rodar o seed.
4. Subir o sistema e conferir o `/health`.
5. Entrar como gestor e conferir o painel.

Critério para declarar a release disponível: pipeline verde na `main`, tag e notas publicadas, o teste do roteiro da demonstração passando e o teste de retomada numa máquina limpa, só com o README. Os três primeiros valeram para a rc1; o teste de retomada transformou a rc1 na `v2.0.0`. O plano era outra equipe fazer esse teste, mas em 04/12 ele foi feito pela IA, num clone novo, e por isso a evidência é mais fraca do que o Caderno pede.
