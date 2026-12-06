# UML · Diagrama de casos de uso

Mostra quem usa o sistema (os atores) e o que cada um faz nele (os casos de uso). Os atores são os seis papéis do sistema; os três fiscais aparecem juntos porque usam os mesmos casos. **Em rosa, os três casos novos da Release 2.0**, um para cada funcionalidade: F1, F2 e F3.

O diagrama está em Mermaid, e o GitHub o desenha direto na página.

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

## Os casos novos e os requisitos

| Caso de uso novo | Funcionalidade | Regra | Quem usa |
| --- | --- | --- | --- |
| Validar saldo e vigência | F1 · Saldo e vigência | RN-01 e RN-02 | o gestor, toda vez que emite uma OS/OFB |
| Consultar pendências | F2 · Minhas pendências | RN-04 | todos os papéis |
| Acompanhar ordens atrasadas | F3 · Alerta de atraso | RN-05 | o gestor e o administrador |

- **Validar saldo e vigência** é incluído («include») em "Emitir OS/OFB": toda emissão passa por ele (F1). O passo a passo está no [diagrama de sequência](05-uml-sequencia.md).
- **Consultar pendências** serve a todos os papéis; cada um vê só o que depende dele (F2).
- **Acompanhar ordens atrasadas** é do gestor e do administrador, pelo painel e pelo filtro (F3). O painel e o selo de atraso aparecem para todos os papéis, mas quem cobra a contratada é o gestor (tarefa "Cobrar a contratada" do [BPMN to-be](../02-processo-e-requisitos/01-processo-bpmn.md)).

Os outros cinco casos já existiam na v1.0.0. Dois deles ganharam regras na 2.0: "Emitir OS/OFB" passou a incluir a validação, e "Gerenciar contratos" passou a seguir a RN-03 (o valor do contrato não pode ficar abaixo do que já foi comprometido em ordens, e a vigência não pode terminar antes do maior prazo já emitido).

O administrador pode executar qualquer caso de uso; as linhas mostram só os que ele usa no dia a dia. A contratada não acessa contratos, relatórios nem o CSV desde a 2.0 (D08 parcial).

Referências: SOMMERVILLE (2018), cap. 5 (Modelagem de sistemas); DENNIS, WIXOM e ROTH (2014), casos de uso.
