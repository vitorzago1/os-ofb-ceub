# UML · Casos de uso

Diagrama em Mermaid (o GitHub desenha direto na página). Em rosa, o que é novo na Release 2.0.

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

