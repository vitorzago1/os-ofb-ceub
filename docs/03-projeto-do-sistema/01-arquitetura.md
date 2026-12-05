# Arquitetura em camadas

O OS/OFB é um monólito Flask com três camadas (ADR-001). As regras de negócio ficam em módulos que não conhecem o Flask e podem ser testados sem navegador (ADR-002).

```mermaid
flowchart TB
    usuario(["👤 Navegador"])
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

| Camada | Pode usar | Não pode usar | Testada por |
| --- | --- | --- | --- |
| Apresentação | regras e dados | (é a de cima) | testes de integração com o `test_client` |
| Regras de negócio | os objetos dos modelos, só para ler | Flask, `request`, sessão, HTML | testes de unidade com data fixa |
| Dados | SQLAlchemy | regras e telas | os testes acima, com banco em memória |

As rotas ainda consultam os modelos diretamente para listar e gravar dados. O que saiu delas foi a decisão: se pode emitir, quem pode agir em cada status, se está atrasada.
