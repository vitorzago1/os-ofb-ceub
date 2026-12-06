# Modelo de dados (ER)

O banco tem 5 tabelas, criadas pelo `models.py` no SQLite. A Release 2.0 não acrescentou tabela nem coluna: saldo e atraso são calculados na hora da consulta ([ADR-003](../07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md)). O esquema foi comparado com o da `v1.0.0` e é idêntico, por isso o mesmo arquivo de banco serve às duas versões. Isso facilita voltar de versão, se for preciso (seção 7 do [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md)).

## Diagrama

Como ler: `||--o{` quer dizer "um para muitos" (um contrato tem zero ou mais ordens). Em `|o--o{`, o lado "um" pode faltar: um registro de auditoria pode ficar sem usuário. Entre parênteses, em cada ligação, está a coluna que faz a ligação (a chave estrangeira).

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

## O que cada tabela guarda

| Tabela | O que guarda | Onde aparece |
| --- | --- | --- |
| `user` | os usuários e o papel de cada um (`role`). A senha fica só como hash. | login e permissões |
| `contract` | os contratos: número, contratada, objeto, valor total e vigência (início e fim) | F1: saldo e vigência |
| `service_order` | as OS/OFB: contrato, tipo, valor, status atual e prazo | F1, F2 e F3 |
| `workflow_event` | cada etapa da esteira: a ação, de qual status para qual, a evidência escrita e quem fez | trilha da ordem |
| `audit_log` | a trilha de auditoria: login, saída, cadastro e edição de contratos, emissões, exportações e etapas | tela Auditoria |

## Valores calculados

Estes valores não estão em nenhuma tabela. São calculados a partir do que já está gravado, toda vez que uma tela precisa deles.

| Valor | Cálculo | Onde | Regra |
| --- | --- | --- | --- |
| Comprometido do contrato | soma de `service_order.value` das ordens do contrato | `services.comprometido()` | RN-01 e RN-03 |
| Saldo do contrato | `contract.total_value` − comprometido | `services.saldo()` | RN-01 |
| Atrasada | `status = "emitida"` e hoje (Brasília) > `due_date` | `services.esta_atrasada()` | RN-05 |
| Dias de atraso | hoje − `due_date` | `services.dias_de_atraso()` | RN-05 |
| Pendência de um papel | o status tem ação para o papel no `TRANSITIONS` | `workflow.acoes_permitidas()` | RN-04 |

Os valores em dinheiro são convertidos para `Decimal` com 2 casas antes de somar, porque o SQLite guarda número com ponto flutuante e a soma direta poderia errar centavos (ADR-003).

As datas e horas são gravadas em UTC e mostradas no horário de Brasília (D11).
