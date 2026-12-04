# Diagramas UML da Release 2.0

Casos de uso, classes, sequência e máquina de estados, em Mermaid (o GitHub desenha direto na página). Em rosa, o que é novo na Release 2.0.

## Casos de uso

```mermaid
flowchart LR
    gestor["👤 Gestor do contrato"]
    contratada["👤 Contratada"]
    fiscais["👤 Fiscais técnico,<br/>requisitante e administrativo"]
    admin["👤 Administrador"]
    subgraph sistema["Sistema OS/OFB"]
        uc1(["Gerenciar contratos"])
        uc2(["Emitir OS/OFB"])
        uc3(["Validar saldo e vigência"])
        uc4(["Registrar etapa da esteira"])
        uc5(["Consultar pendências"])
        uc6(["Acompanhar ordens atrasadas"])
        uc7(["Exportar relatórios"])
        uc8(["Consultar auditoria"])
    end
    gestor --- uc1
    gestor --- uc2
    gestor --- uc4
    gestor --- uc5
    gestor --- uc6
    gestor --- uc7
    gestor --- uc8
    contratada --- uc4
    contratada --- uc5
    fiscais --- uc4
    fiscais --- uc5
    fiscais --- uc7
    admin --- uc5
    admin --- uc6
    admin --- uc8
    uc2 -.->|"«include»"| uc3
    classDef novo fill:#fde7f3,stroke:#be185d,stroke-width:2px
    class uc3,uc5,uc6 novo
```

- **Validar saldo e vigência** é incluído («include») em "Emitir OS/OFB": toda emissão passa por ele (F1).
- **Consultar pendências** serve a todos os papéis; cada um vê só o que depende dele (F2).
- **Acompanhar ordens atrasadas** é do gestor e do administrador, pelo painel e pelo filtro (F3).
- O administrador pode executar qualquer caso de uso; as linhas mostram só os que ele usa no dia a dia. A contratada não acessa contratos nem relatórios desde a 2.0 (D08 parcial).

## Classes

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

## Sequência: emitir OS/OFB com validação de saldo

```mermaid
sequenceDiagram
    actor G as Gestor
    participant R as Rota order_new (app.py)
    participant F as OrderForm (forms.py)
    participant S as services.py
    participant B as Banco (models.py)
    G->>R: POST /orders/new (contrato, valor, prazo)
    R->>F: validate_on_submit()
    F-->>R: campos válidos (valor finito, 2 casas, mínimo R$ 0,01)
    R->>B: busca o contrato
    B-->>R: contrato e suas ordens
    R->>S: validar_emissao(contrato, valor, prazo, hoje_brasilia())
    S->>S: saldo = total − soma das ordens, em Decimal
    alt valor acima do saldo ou prazo fora da vigência
        S-->>R: ["Valor excede o saldo de R$ 5.000,00."]
        R-->>G: formulário de novo, com o aviso. Nada é gravado.
    else dentro do saldo e da vigência
        S-->>R: [] (nenhum erro)
        R->>B: grava a ServiceOrder e o WorkflowEvent "emitir"
        R->>B: grava o AuditLog "CREATE"
        R-->>G: abre a ordem com "OS/OFB emitida."
    end
```

## Máquina de estados da OS/OFB

Igual à da v1.0.0: 12 status e 3 voltas (não conformidade, não aderência e pendência documental). A Release 2.0 não mudou a esteira; só passou a validar a entrada (F1) e a marcar o atraso no primeiro estado (F3).

```mermaid
stateDiagram-v2
    state "Emitida" as emitida
    state "Recebimento provisório" as rp
    state "Avaliação de qualidade" as aq
    state "Avaliação de aderência" as aa
    state "Demanda de correção" as dc
    state "Recebimento definitivo" as rd
    state "Glosa/sanção" as gs
    state "Faturamento" as fat
    state "Nota fiscal" as nf
    state "Regularidades" as reg
    state "Liquidação" as liq
    state "Paga" as paga
    [*] --> emitida : gestor emite (F1 valida saldo e vigência)
    emitida --> rp : Objeto entregue (contratada)
    rp --> aq : Recebimento provisório (fiscal técnico)
    aq --> aa : Avaliação conforme (fiscal técnico ou requisitante)
    aq --> dc : Não conformidade
    aa --> rd : Aderente (fiscal administrativo)
    aa --> dc : Não aderente
    dc --> rp : Correção entregue (contratada)
    rd --> gs : Recebimento definitivo (fiscal técnico ou requisitante)
    gs --> fat : Glosa/sanção verificada (gestor ou fiscal administrativo)
    fat --> nf : Faturamento autorizado (gestor)
    nf --> reg : Nota fiscal registrada (contratada)
    reg --> reg : Pendência documental (fiscal administrativo)
    reg --> liq : Regularidades comprovadas (fiscal administrativo)
    liq --> paga : Pagamento registrado (fiscal administrativo)
    paga --> [*]
    note right of emitida
        F3: atrasada quando hoje passou do prazo
        e a ordem ainda está emitida (RN-05)
    end note
```

O administrador pode executar todas as transições (defeito D21, registrado como débito para a 3.0). A matriz completa de papel × status está no teste `test_matriz_papel_status_acao`.

Referências: SOMMERVILLE (2018), cap. 5 (Modelagem de sistemas); DENNIS, WIXOM e ROTH (2014), casos de uso, classes e sequência.
