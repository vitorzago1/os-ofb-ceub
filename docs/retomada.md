# Roteiro de retomada

Para quem vai assumir o OS/OFB sem a ajuda do grupo: como subir, configurar, verificar, voltar uma versão e o que pode dar errado.

## 1. Versões

| Tag | O que é |
| --- | --- |
| `v1.0.0` | código-base entregue pelo professor, sem mudanças (01/12/2026) |
| `v2.0.0-rc1` | Release 2.0 completa, antes do teste de retomada |
| `v2.0.0` | Release 2.0 confirmada pelo teste de retomada |

As mudanças de cada versão estão no [CHANGELOG.md](../CHANGELOG.md) e nas notas da release, no GitHub (aba Releases). Com o sistema no ar, `GET /health` mostra a versão que está rodando.

## 2. Subir do zero

Pré-requisitos: **Python 3.12** e Git. O Python 3.9 que vem no macOS não serve (defeito D01).

Windows (PowerShell):

```powershell
git clone https://github.com/vitorzago1/os-ofb-ceub.git
cd os-ofb-ceub
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
flask --app app seed
flask --app app run
```

macOS, Linux ou WSL2:

```bash
git clone https://github.com/vitorzago1/os-ofb-ceub.git
cd os-ofb-ceub
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
flask --app app seed
flask --app app run
```

Abra `http://127.0.0.1:5000`. No macOS, use esse endereço, e não `localhost:5000`: o Receptor AirPlay do macOS também usa a porta 5000 e responde 403 em `localhost`. Para usar outra porta, suba com `flask --app app run --port 5001`. O atalho `python app.py` faz o seed e sobe o sistema num comando só.

## 3. Configurações

Ficam no arquivo `.env`, que nunca vai para o GitHub. O modelo é o `.env.example`.

| Variável | Para que serve | O que fazer |
| --- | --- | --- |
| `SECRET_KEY` | assina a sessão e o token dos formulários | gere uma chave com `python -c "import secrets; print(secrets.token_hex(32))"` |
| `DATABASE_URL` | endereço do banco | sem ela, o banco é o arquivo `os_ofb.db` na pasta do projeto |
| `COOKIE_SECURE` | `1` envia o cookie só por HTTPS | deixe `0` em `http://127.0.0.1` |

## 4. Banco e dados iniciais

- `flask --app app seed` cria as tabelas, os 6 usuários de demonstração (um por papel) e o cenário da apresentação, com datas calculadas a partir do dia em que o comando roda: o contrato CT-002/2026 com R$ 95.000,00 comprometidos e R$ 5.000,00 de saldo, uma OS atrasada há 3 dias e ordens em vários status.
- Rodar o seed de novo não duplica nada: os usuários só são criados se o banco não tiver nenhum, e o cenário só se não houver nenhuma ordem.
- Para começar do zero: pare o sistema, apague o arquivo `os_ofb.db` e rode o seed de novo.
- O contrato CT-001/2026 tem vigência fixa até 31/12/2026. Depois dessa data ele não aceita ordem nova, como manda a RN-02. Isso é esperado; a demonstração usa o CT-002.

## 5. Saúde e logs

- `GET /health` responde `{"status": "ok", "banco": "ok", "versao": "2.0.0"}` sem pedir login. Se o banco não responde, devolve o código 503 com `"status": "erro"`.
- O Flask escreve o log no terminal onde o sistema está rodando, inclusive o erro completo quando acontece um erro 500. O usuário vê só a tela "Algo deu errado".
- A trilha de auditoria (menu Auditoria, para admin e gestor) registra login, saída, cadastros, emissões, exportações e cada etapa da esteira.

## 6. Testes e pipeline

```bash
pip install -r requirements-dev.txt
pytest --cov
```

O GitHub Actions roda os mesmos testes a cada push e a cada pull request. Pelo combinado do grupo, a main só recebe código por pull request aprovado por outro integrante (ver [GUIA_GIT.md](../GUIA_GIT.md)).

## 7. Rollback e recuperação

| Situação | O que fazer |
| --- | --- |
| A versão nova deu problema | `git checkout v2.0.0-rc1` (ou `v1.0.0`), `pip install -r requirements.txt` e suba de novo. |
| Precisa dos dados de antes | A 2.0 não mudou o esquema do banco (nenhuma tabela ou coluna nova, ADR-003). O mesmo `os_ofb.db` funciona na `v1.0.0` e na `v2.0.0`. |
| Backup | Com o sistema parado, copie o arquivo `os_ofb.db`. Para restaurar, coloque a cópia de volta no lugar. |
| Banco corrompido ou dados de teste demais | Apague o `os_ofb.db` e rode `flask --app app seed`. |

## 8. Riscos conhecidos

| Risco | Efeito | O que fazer |
| --- | --- | --- |
| Chave secreta padrão e senhas de demonstração na tela de login (D22, issue #22) | quem publicar sem `.env` usa uma chave conhecida | sempre definir `SECRET_KEY` no `.env`; não usar os usuários de demonstração fora da aula |
| Contratada vê ordens de todos os contratos (D08 parcial, issue #8) | não há vínculo entre usuário e contrato | ela já não acessa contratos nem relatórios; o vínculo fica para a 3.0 |
| Admin executa todos os passos (D21, issue #21) | não há segregação de funções | usar o admin só para administração; correção na 3.0 |
| SQLite | não aguenta muitos usuários gravando ao mesmo tempo | suficiente para a disciplina; banco gerenciado na 3.0 (ADR-001) |
| Fuso fixo UTC−3 | se o horário de verão voltar, "hoje" e as horas da trilha ficam 1 hora erradas no verão | ajustar `FUSO_BRASILIA` em `services.py` |
| Porta 5000 no macOS | o Receptor AirPlay também usa a porta 5000, e `http://localhost:5000` responde 403 (achado no ensaio de 04/12) | abrir `http://127.0.0.1:5000` ou subir com `flask --app app run --port 5001` |
| Pendência documental | depois de "Pendência documental", a ordem continua na fila do fiscal administrativo, mas quem precisa agir é a contratada | registrado para a 2.1 |

Os outros defeitos em aberto (D09, D10, D17, D19, D20) estão nas issues do GitHub, com severidade e módulo.

## 9. Teste de retomada

Um colega de outra equipe, que nunca viu o projeto, sobe o sistema numa máquina limpa seguindo só este roteiro e o README, sem ajuda falada. Organização: Gabriel.

**Ensaio interno em 04/12 (não substitui o teste com outra equipe).** Feito pelo grupo, com a ferramenta de IA, num clone novo do branch do PR #33, num Mac com macOS 26 e Python 3.12, seguindo só o README: o sistema subiu em 13 segundos (o pip usou o cache da máquina; numa máquina limpa ele baixa os pacotes), o `/health` respondeu ok, o login do gestor abriu o painel e "Minhas pendências", e os 95 testes passaram com 93% de cobertura. Achado: `http://localhost:5000` responde 403 no macOS, porque o Receptor AirPlay usa a mesma porta; o README e a seção 8 passaram a avisar.

Teste oficial, para preencher no dia:

| Item | Registro |
| --- | --- |
| Data e hora | |
| Quem executou (equipe) | |
| Máquina e sistema operacional | |
| Versão testada | `v2.0.0-rc1` |
| Tempo até o sistema no ar | |
| Passos em que travou ou pediu ajuda | |
| `/health` respondeu ok? | |
| Conseguiu entrar e ver o painel? | |
| Resultado | passou / falhou |
| Ajustes feitos no README depois do teste | |

Se passar, a `v2.0.0-rc1` vira a `v2.0.0`. O resultado também entra no A11 (aceite).

## 10. Quem sabe o quê

| Assunto | Quem procurar |
| --- | --- |
| Plano, cronograma, riscos e aceite (docs/gestao) | Felipe |
| Processo (BPMN), requisitos, rastreabilidade e diagramas | Gabriel |
| Funcionalidades F1, F2 e F3 e arquitetura (ADRs) | Matheus |
| Ambiente, testes, pipeline, issues e release | Vitor |
