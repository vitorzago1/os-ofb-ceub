# UML: casos de uso

O diagrama mostra quem usa o sistema e o que cada um faz nele. Os atores são os seis papéis do sistema; os três fiscais aparecem juntos porque usam os mesmos casos. Em laranja estão os três casos novos da Release 2.0, um para cada funcionalidade.

```mermaid
flowchart LR
    gestor["Gestor do contrato"]
    contratada["Contratada"]
    fiscais["Fiscais técnico,<br/>requisitante e administrativo"]
    admin["Administrador"]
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
    classDef novo fill:#fdebdd,stroke:#c2410c,stroke-width:2px
    class uc3,uc5,uc6 novo
```

- Validar saldo e vigência (F1) está incluído em "Emitir OS/OFB": toda emissão passa por ele. O passo a passo está no [diagrama de sequência](05-uml-sequencia.md).
- Consultar pendências (F2) serve a todos os papéis, e cada um vê só o que depende dele.
- Acompanhar ordens atrasadas (F3) é do gestor e do administrador, pelo painel e pelo filtro. Quem cobra a contratada é o gestor.

Os outros cinco casos já existiam na v1.0.0. "Gerenciar contratos" ganhou a regra da edição: o valor do contrato não pode ficar abaixo do que já foi comprometido. O administrador pode fazer qualquer caso de uso; as linhas mostram só os do dia a dia. Desde a 2.0, a contratada não acessa contratos, relatórios nem o CSV.
