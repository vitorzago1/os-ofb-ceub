# Estrutura do código

O sistema é um monolito em camadas: as rotas ficam no `app.py`, as regras de negócio no `services.py` e no `workflow.py`, e as tabelas no `models.py`. Por que foi assim está na [arquitetura](../03-projeto-do-sistema/01-arquitetura.md).

```text
os-ofb-ceub/
├── app.py              rotas, login, papéis, auditoria, telas de erro, /health e o comando seed
├── services.py         regras de saldo, vigência e atraso; data de Brasília e valores em reais
├── workflow.py         a esteira: quem pode fazer o quê em cada status (base das pendências)
├── models.py           as 5 tabelas: usuário, contrato, ordem, etapa da esteira e auditoria
├── forms.py            os 4 formulários e a validação dos campos
├── config.py           lê o .env: chave secreta, banco e cookies
├── dados_demo.py       cenário da apresentação, com datas a partir de hoje
├── templates/          as 11 telas (Jinja2)
├── static/style.css    ajustes visuais por cima do Bootstrap
├── tests/              os testes automatizados (pytest)
├── docs/               a documentação da entrega
├── .github/            o pipeline (workflows/testes.yml) e os modelos de PR e de issue
├── requirements.txt    dependências com versão fixa (o requirements-dev.txt soma as de teste)
├── .python-version     fixa o Python 3.12
├── .env.example        modelo do .env
├── README.md           o que é o sistema e como rodar
└── CHANGELOG.md        o que mudou em cada versão
```

Ficam fora do Git: a pasta `.venv/`, o arquivo `.env` e o banco `os_ofb.db`.

## O caminho de um pedido

Quando o gestor emite uma OS/OFB, o pedido passa por estas partes, nesta ordem:

1. A rota, no `app.py`, confere se a pessoa entrou no sistema e se o papel dela pode usar aquela tela.
2. O formulário, no `forms.py`, confere o formato dos campos.
3. A regra, no `services.py`, confere o saldo e a vigência. Ela só responde se pode ou não; não grava nada.
4. Se estiver tudo certo, a rota grava a ordem e o registro de auditoria pelo `models.py`.
5. A tela, em `templates/`, mostra a ordem criada ou o aviso de erro.

Registrar uma etapa da esteira segue o mesmo caminho, só que quem responde se a ação pode ser feita é o `workflow.py`.
