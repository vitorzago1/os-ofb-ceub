# UML · Classes

Diagrama em Mermaid (o GitHub desenha direto na página). Em rosa, o que é novo na Release 2.0.

As classes são as do `models.py`, sem métodos novos. As regras ficam em dois módulos sem Flask (ADR-002).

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
        +hoje_brasilia() date
    }
    class workflow {
        <<módulo>>
        +TRANSITIONS dict
        +acoes_permitidas(status, papel) list
    }
    Contract "1" --> "0..*" ServiceOrder : orders
    ServiceOrder "1" *-- "0..*" WorkflowEvent : events
    User "1" --> "0..*" ServiceOrder : emite
    User "1" --> "0..*" WorkflowEvent : executa
    User "0..1" --> "0..*" AuditLog : gera
    services ..> Contract : lê
    services ..> ServiceOrder : lê
    workflow ..> ServiceOrder : status
```

