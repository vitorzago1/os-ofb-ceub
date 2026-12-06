# UML · Diagrama de classes

Mostra as cinco classes do `models.py`, que são as tabelas do [modelo de dados](02-modelo-de-dados.md), e os dois módulos de regras da Release 2.0, `services.py` e `workflow.py`. Os módulos aparecem com a marca «módulo» porque não são classes: são arquivos Python com funções.

As classes não ganharam métodos novos na 2.0. As regras ficam nos dois módulos, que não dependem do Flask ([ADR-002](../07-sustentacao-e-encerramento/02-adrs/ADR-002-regras-numa-camada-de-servico.md)).

O diagrama está em Mermaid, e o GitHub o desenha direto na página.

```mermaid
classDiagram
    direction LR
    class User {
        +int id
        +str name
        +str username
        +str email
        +str password_hash
        +str role
        +bool active
        +set_password(senha)
        +check_password(senha) bool
    }
    class Contract {
        +int id
        +str number
        +str supplier
        +str object
        +Decimal total_value
        +date start_date
        +date end_date
    }
    class ServiceOrder {
        +int id
        +str number
        +str kind
        +str description
        +Decimal value
        +str status
        +date due_date
    }
    class WorkflowEvent {
        +int id
        +str action
        +str from_status
        +str to_status
        +str notes
        +datetime created_at
    }
    class AuditLog {
        +int id
        +str action
        +str entity
        +int entity_id
        +str detail
        +str ip
        +datetime created_at
    }
    class services {
        <<módulo>>
        +saldo(contrato) Decimal
        +comprometido(contrato) Decimal
        +validar_emissao(contrato, valor, prazo, hoje) list
        +validar_edicao_contrato(contrato, total, fim) list
        +esta_atrasada(ordem, hoje) bool
        +dias_de_atraso(ordem, hoje) int
        +hoje_brasilia(agora=None) date
        +hora_brasilia(momento) datetime
        +data_hora(momento) str
        +dinheiro(valor) Decimal
        +brl(valor) str
        +celula_segura(texto) str
    }
    class workflow {
        <<módulo>>
        +TRANSITIONS dict
        +ROTULOS_STATUS dict
        +ROTULOS_PAPEIS dict
        +ROTULOS_ACOES dict
        +TODOS_OS_STATUS list
        +acoes_permitidas(status, papel) list
        +rotulo_status(status) str
        +rotulo_papel(papel) str
        +rotulo_acao(acao) str
    }
    Contract "1" --> "0..*" ServiceOrder : orders
    ServiceOrder "1" *-- "0..*" WorkflowEvent : events
    User "1" --> "0..*" ServiceOrder : emite
    User "1" --> "0..*" WorkflowEvent : executa
    User "0..1" --> "0..*" AuditLog : gera
    services ..> Contract : lê
    services ..> ServiceOrder : lê
```

## Como ler

- **Linha cheia com seta e números** (`"1" --> "0..*"`): associação. Um contrato tem zero ou mais ordens; um usuário emite zero ou mais ordens.
- **Losango cheio** (`*--`), entre `ServiceOrder` e `WorkflowEvent`: composição. Os eventos da trilha fazem parte da ordem: se a ordem for apagada, os eventos vão junto (`cascade="all, delete-orphan"` no `models.py`).
- **Linha tracejada** (`..>`): dependência. O `services` lê os objetos, mas não grava nada. O `workflow` não tem seta porque não usa nenhuma classe: recebe só textos (o status e o papel) e devolve as ações.

O diagrama mostra os campos principais. A lista completa, com as chaves estrangeiras e as datas de criação, está no [modelo de dados](02-modelo-de-dados.md).

## As funções e os requisitos

| Função | Regra | Funcionalidade |
| --- | --- | --- |
| `services.saldo()` e `comprometido()` | RN-01 | F1 |
| `services.validar_emissao()` | RN-01 e RN-02 | F1 |
| `services.validar_edicao_contrato()` | RN-03 | F1 |
| `workflow.acoes_permitidas()` | RN-04 | F2 |
| `services.esta_atrasada()` e `dias_de_atraso()` | RN-05 | F3 |
| `services.hoje_brasilia()` | dá o "hoje" no horário de Brasília, usado pela RN-02 e pela RN-05 | F1 e F3 |

Referências: SOMMERVILLE (2018), cap. 5 (Modelagem de sistemas); DENNIS, WIXOM e ROTH (2014), classes.
