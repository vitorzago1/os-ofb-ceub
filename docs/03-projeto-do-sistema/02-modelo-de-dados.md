# Modelo de dados

O banco tem 5 tabelas, criadas pelo `models.py` no SQLite: `user` (usuários e o papel de cada um, com a senha só como hash), `contract` (contratos), `service_order` (as OS/OFB), `workflow_event` (cada etapa da esteira, com a evidência) e `audit_log` (a auditoria). A Release 2.0 não criou tabela nem coluna: o esquema é igual ao da `v1.0.0`, e o mesmo arquivo de banco serve às duas versões.

`||--o{` quer dizer "um para muitos": um contrato tem zero ou mais ordens. Em `|o--o{`, o lado "um" pode faltar: um registro de auditoria pode ficar sem usuário.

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
        date due_date "pode ser nulo"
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

Alguns valores não ficam em tabela nenhuma: são calculados na hora, a partir do que já está gravado ([ADR-003](../07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md)).

- Comprometido: a soma do valor das ordens do contrato (`services.comprometido()`).
- Saldo: o valor total do contrato menos o comprometido (`services.saldo()`).
- Atrasada e dias de atraso: status "emitida" e hoje, no horário de Brasília, depois do prazo (`services.esta_atrasada()` e `dias_de_atraso()`).
- Pendência de um papel: o status atual tem ação para o papel no `TRANSITIONS` (`workflow.acoes_permitidas()`).

Os valores em dinheiro são somados em `Decimal`, com 2 casas, porque o SQLite guarda número em ponto flutuante e a soma direta poderia errar centavos. Datas e horas são gravadas em UTC e mostradas no horário de Brasília.

Na prática, uma emissão aprovada liga a ordem a um contrato. As etapas de fiscalização ficam no histórico da ordem e a auditoria registra a ação. Para mostrar o saldo, o sistema consulta os valores que já estão no banco e faz a conta na hora. Foi possível aproveitar as tabelas existentes para incluir as três melhorias.
