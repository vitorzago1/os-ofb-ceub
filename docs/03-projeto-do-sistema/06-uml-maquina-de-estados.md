# UML · Máquina de estados da OS/OFB

Diagrama em Mermaid (o GitHub desenha direto na página). Em rosa, o que é novo na Release 2.0.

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
