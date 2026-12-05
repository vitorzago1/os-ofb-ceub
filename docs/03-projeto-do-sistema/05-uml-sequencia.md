# UML · Sequência: emitir OS/OFB com validação de saldo

Diagrama em Mermaid (o GitHub desenha direto na página). Em rosa, o que é novo na Release 2.0.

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

