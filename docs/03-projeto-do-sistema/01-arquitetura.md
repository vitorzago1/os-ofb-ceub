# Arquitetura

O OS/OFB é um monólito em camadas: um programa Flask só, que roda num processo e guarda os dados num arquivo SQLite. Por dentro, o código fica em três camadas: apresentação, regras de negócio e dados.

```mermaid
flowchart TB
    usuario(["Navegador"])
    subgraph apresentacao["Apresentação"]
        rotas["app.py<br/>rotas, login, papéis, telas de erro"]
        telas["templates/<br/>Jinja2 + Bootstrap"]
        formularios["forms.py<br/>validação dos campos"]
    end
    subgraph regras["Regras de negócio (sem Flask)"]
        workflow["workflow.py<br/>TRANSITIONS, acoes_permitidas,<br/>nomes por extenso"]
        services["services.py<br/>saldo, validar_emissao, esta_atrasada,<br/>hoje_brasilia, brl"]
    end
    subgraph dados["Dados"]
        models["models.py<br/>SQLAlchemy"]
        banco[("SQLite<br/>os_ofb.db")]
    end
    usuario <--> rotas
    rotas --> telas
    rotas --> formularios
    rotas --> workflow
    rotas --> services
    rotas --> models
    services -.-> models
    models --> banco
```

- Apresentação (`app.py`, `templates/`, `forms.py`): recebe o pedido do navegador, confere o login e o papel do usuário, valida os campos e devolve a tela. As telas de erro e a rota `/health` também ficam aqui.
- Regras de negócio (`services.py`, `workflow.py`): o `services.py` diz se uma OS/OFB pode ser emitida (saldo e vigência) e se uma ordem está atrasada. O `workflow.py` diz quem pode agir em cada status. Nenhum dos dois usa o Flask, e até a data de hoje chega por parâmetro.
- Dados (`models.py` e o arquivo `os_ofb.db`): as 5 tabelas do [modelo de dados](02-modelo-de-dados.md), com SQLAlchemy.

A linha tracejada quer dizer que o `services.py` só lê o contrato ou a ordem que a rota entrega; ele não importa o `models.py`.

## Por que essa arquitetura

A gente manteve o Flask e o SQLite que já vinham no projeto do professor. O prazo de seis dias era para melhorar o sistema que já existia. A mudança da 2.0 foi tirar as regras do `app.py` e colocar em módulos sem Flask, para testar cada regra sozinha, com data fixa. Antes de mexer nas regras, vieram os testes de caracterização, preparados com apoio da IA. Eles passaram antes e depois da mudança (PR #28). Saldo e atraso são calculados na hora da consulta, e não guardados no banco, para não correr o risco de um valor ficar desatualizado. A divisão em camadas ajuda na manutenção, porque dá para mudar uma camada sem reescrever as outras (SOMMERVILLE, 2018, cap. 6).

O ponto fraco é o SQLite, que não aguenta muitos usuários gravando ao mesmo tempo; para uso real, a troca do banco fica para a 3.0. E as rotas ainda consultam os modelos direto para listar e gravar: o que saiu delas foi a decisão (se pode emitir, quem pode agir, se está atrasada).

Cada decisão está explicada num ADR, com as alternativas que foram descartadas: [ADRs](../07-sustentacao-e-encerramento/02-adrs/) 001 (Flask, SQLite e camadas), 002 (regras numa camada de serviço) e 003 (saldo e atraso calculados na consulta).
