# Mapa de requisitos

A gente começa por um problema e segue as setas até a história, a regra e o teste que confere aquela regra. O mapa também indica os defeitos corrigidos junto com cada história. Nessa etapa, a gente usou Mermaid no lugar do Miro e contou com a IA para montar o desenho, porque o desenho pode ficar ao lado do código e abrir direto no GitHub.

```mermaid
flowchart LR
    subgraph PROB["Problema no OS/OFB de sala"]
        P1["Na emissão: aceitava ordem acima do saldo,<br/>com prazo no passado ou em contrato vencido"]
        P2["Na fila: cada fiscal procurava, status por status,<br/>as ordens que dependiam dele"]
        P3["No prazo: o prazo vencia<br/>e nenhuma tela avisava"]
    end
    subgraph HIST["Histórias da Release 2.0, todas Must"]
        F1["F1 · Saldo e vigência na emissão<br/>issue 25 · PR 29"]
        F2["F2 · Minhas pendências<br/>issue 26 · PR 30"]
        F3["F3 · Alerta de atraso<br/>issue 27 · PR 31"]
    end
    subgraph REGRAS["Regras de negócio"]
        RN01["Saldo: valor da ordem até o saldo do contrato"]
        RN02["Vigência: prazo dentro da vigência,<br/>e contrato vencido não recebe ordem"]
        RN03["Edição: o contrato não fica abaixo<br/>do comprometido nem antes do maior prazo"]
        RN04["Pendência: a ordem é do papel<br/>que tem uma ação no status atual"]
        RN05["Atraso: ordem emitida com o prazo<br/>vencido está atrasada"]
    end
    subgraph TESTES["Testes automatizados, no pipeline a cada PR"]
        T01["test_rn01_ · 5 testes"]
        T02["test_rn02_ · 5 testes<br/>e test_hoje_segue_o_horario_de_brasilia"]
        T03["test_rn03_ · 3 testes"]
        T04["test_rn04_ · 6 testes"]
        T05["test_rn05_ · 8 testes"]
        TDEMO["test_roteiro_demo<br/>o roteiro da apresentação"]
    end
    subgraph DEFEITOS["Defeitos corrigidos junto"]
        DF0["issue 3 · emissão sem saldo nem vigência"]
        DF1["issues 4, 5, 6 e 13 · validação dos formulários"]
        DF2["issue 8 em parte · contratada fora de<br/>Contratos, Relatórios e CSV"]
        DF3["issue 18 · ordem sem prazo derrubava a lista"]
    end
    P1 --> F1
    P2 --> F2
    P3 --> F3
    F1 --> RN01
    F1 --> RN02
    F1 --> RN03
    F2 --> RN04
    F3 --> RN05
    RN01 --> T01
    RN02 --> T02
    RN03 --> T03
    RN04 --> T04
    RN05 --> T05
    F1 --> TDEMO
    F2 --> TDEMO
    F3 --> TDEMO
    T01 -->|"provam a correção"| DF0
    T02 -->|"provam a correção"| DF0
    F1 -.->|"mesmo PR"| DF1
    F2 -.->|"mesmo PR"| DF2
    F3 -.->|"mesmo PR"| DF3
```

A seta cheia mostra de onde vem cada coisa. Do problema sai a história, da história vem a regra e o teste confere a regra. A seta tracejada aponta para um defeito corrigido no mesmo PR da história.

O que ficou de fora da 2.0 está no [backlog MoSCoW](04-backlog-moscow.md).
