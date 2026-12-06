# UML: diagrama de classes

O diagrama mostra as cinco classes do `models.py`, que são as tabelas do [modelo de dados](02-modelo-de-dados.md), e os dois módulos de regras da Release 2.0, `services.py` e `workflow.py`. Os módulos levam a marca «módulo» porque não são classes: são arquivos Python com funções. As classes não ganharam métodos novos na 2.0; as regras ficam nos módulos, que não dependem do Flask.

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

A seta com números é uma associação: um contrato tem zero ou mais ordens. O losango cheio entre `ServiceOrder` e `WorkflowEvent` é composição: se a ordem for apagada, os eventos da trilha vão junto. A linha tracejada é dependência: o `services` lê os objetos, mas não grava nada. O `workflow` não tem seta porque recebe só textos (o status e o papel) e devolve as ações.

As funções que fazem as três histórias são `saldo()`, `validar_emissao()` e `validar_edicao_contrato()` (F1), `acoes_permitidas()` (F2) e `esta_atrasada()` e `dias_de_atraso()` (F3).
