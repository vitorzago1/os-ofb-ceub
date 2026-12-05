# Modelo de dados (ER)

São as 5 tabelas que o `models.py` cria no SQLite. A Release 2.0 não acrescentou tabela nem coluna: saldo e atraso são calculados na consulta (ADR-003). O esquema foi comparado com o da `v1.0.0` e é idêntico, por isso o mesmo arquivo de banco serve às duas versões.

```mermaid
erDiagram
    user ||--o{ service_order : "emite (created_by)"
    user ||--o{ workflow_event : "executa (actor_id)"
    user |o--o{ audit_log : "gera (actor_id)"
    contract ||--o{ service_order : "tem (contract_id)"
    service_order ||--o{ workflow_event : "tem (order_id)"
    user {
        int id PK
        string name
        string username UK
        string email UK
        string password_hash
        string role
        bool active
        datetime created_at
    }
    contract {
        int id PK
        string number UK
        string supplier
        text object
        numeric total_value
        date start_date
        date end_date
        datetime created_at
    }
    service_order {
        int id PK
        string number UK
        int contract_id FK
        string kind "OS ou OFB"
        text description
        numeric value
        string status
        date due_date "pode ser nulo (D18)"
        int created_by FK
        datetime created_at
        datetime updated_at
    }
    workflow_event {
        int id PK
        int order_id FK
        string action
        string from_status
        string to_status
        text notes "evidência da etapa"
        int actor_id FK
        datetime created_at "gravado em UTC"
    }
    audit_log {
        int id PK
        int actor_id FK
        string action
        string entity
        int entity_id
        text detail
        string ip
        datetime created_at "gravado em UTC"
    }
```

Valores calculados, que não estão em nenhuma tabela:

| Valor | Cálculo | Onde |
| --- | --- | --- |
| Comprometido do contrato | soma de `service_order.value` das ordens do contrato | `services.comprometido()` |
| Saldo do contrato | `contract.total_value` − comprometido | `services.saldo()` |
| Atrasada | `status = "emitida"` e hoje (Brasília) > `due_date` | `services.esta_atrasada()` |
| Dias de atraso | hoje − `due_date` | `services.dias_de_atraso()` |
| Pendência de um papel | o status tem ação para o papel no `TRANSITIONS` | `workflow.acoes_permitidas()` |

As datas e horas são gravadas em UTC e mostradas no horário de Brasília (D11).
