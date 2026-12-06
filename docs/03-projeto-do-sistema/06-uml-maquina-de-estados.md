# UML · Máquina de estados da OS/OFB

Mostra os 12 status por que uma OS/OFB passa, de "Emitida" a "Paga", e a ação que leva de um status para o outro. Entre parênteses está o papel que pode executar a ação; nas voltas de não conformidade e não aderência, é o mesmo papel da avaliação. Os status e as ações são os do dicionário `TRANSITIONS`, no `workflow.py`.

A esteira é igual à da v1.0.0: 12 status e 3 voltas (não conformidade, não aderência e pendência documental). A Release 2.0 não mudou a esteira; só passou a validar a entrada (F1) e a marcar o atraso no primeiro estado (F3).

O diagrama está em Mermaid, e o GitHub o desenha direto na página.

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
        e a ordem ainda está emitida (RN-05)
    end note
```

## A esteira e os requisitos

- **F1 (RN-01 e RN-02):** a validação acontece na seta de entrada. A ordem só passa a existir, em "Emitida", se o valor couber no saldo e o prazo estiver na vigência.
- **F2 (RN-04):** uma ordem é pendência de um papel quando o status atual tem uma seta que esse papel pode executar. Por isso a tela Minhas pendências usa a mesma tabela `TRANSITIONS` que a tela da ordem.
- **F3 (RN-05):** a ordem só conta como atrasada em "Emitida", ou seja, enquanto a contratada não entregou. Uma ordem em correção não conta pelo prazo original, porque a contratada já entregou uma vez.

O administrador pode executar todas as transições (defeito D21, registrado como débito para a 3.0). A matriz completa de papel × status está no teste `test_matriz_papel_status_acao`.

Referências: SOMMERVILLE (2018), cap. 5 (Modelagem de sistemas); DENNIS, WIXOM e ROTH (2014), casos de uso, classes e sequência.
