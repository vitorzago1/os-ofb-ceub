# UML: máquina de estados da OS/OFB

O diagrama mostra os 12 status por que uma OS/OFB passa, de "Emitida" a "Paga", e a ação que leva de um status para o outro. Entre parênteses está o papel que pode fazer a ação; nas voltas de não conformidade e não aderência, é o mesmo papel da avaliação. Os status e as ações são os do `TRANSITIONS`, no `workflow.py`.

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
    [*] --> emitida : gestor ou admin emite (F1 valida saldo e vigência)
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
        e a ordem ainda está emitida
    end note
```

A esteira é a mesma da v1.0.0, com as 3 voltas (não conformidade, não aderência e pendência documental). A Release 2.0 não mudou a esteira:

- F1: a validação acontece na seta de entrada. A ordem só passa a existir se o valor couber no saldo e o prazo estiver na vigência.
- F2: uma ordem é pendência de um papel quando o status atual tem uma seta que esse papel pode fazer. Por isso Minhas pendências usa o mesmo `TRANSITIONS` da tela da ordem.
- F3: a ordem só conta como atrasada em "Emitida", enquanto a contratada não entregou. Uma ordem em correção não conta pelo prazo original.

O administrador pode fazer todas as transições. Separar isso (segregação de funções) ficou para a 3.0.
