# Mapa de requisitos da Release 2.0

O mapa liga o problema às histórias, às regras de negócio, aos testes que protegem cada regra e aos defeitos corrigidos junto com cada história. Num grupo à parte fica o que não entrou nesta entrega. Ele resume, num desenho, a [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md), a [Ficha 7](../09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md) e as issues #25 a #27.

A rubrica sugere "Miro ou similar"; o mapa foi feito em Mermaid para ficar no repositório, versionado junto com o código, e o GitHub desenha o diagrama direto na página.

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
        RN01["RN-01 · valor da ordem até o saldo do contrato"]
        RN02["RN-02 · prazo dentro da vigência,<br/>e contrato vencido não recebe ordem"]
        RN03["RN-03 · edição do contrato não fica abaixo<br/>do comprometido nem antes do maior prazo"]
        RN04["RN-04 · a ordem é pendência do papel<br/>que tem uma ação no status atual"]
        RN05["RN-05 · ordem emitida com o prazo<br/>vencido está atrasada"]
    end
    subgraph TESTES["Testes automatizados, no pipeline a cada PR"]
        T01["test_rn01_ · 5 testes"]
        T02["test_rn02_ · 5 testes<br/>e test_hoje_segue_o_horario_de_brasilia"]
        T03["test_rn03_ · 3 testes"]
        T04["test_rn04_ · 6 testes"]
        T05["test_rn05_ · 8 testes"]
        TDEMO["test_roteiro_demo<br/>o roteiro da apresentação"]
    end
    subgraph DEFEITOS["Defeitos tratados junto"]
        D03["D03 · emissão sem saldo nem vigência"]
        DF1["D04, D05, D06 e D13 · validação dos formulários<br/>testes test_d04_, test_d05_, test_d06_ e test_d13_"]
        DF2["D08 em parte · contratada fora de<br/>Contratos, Relatórios e CSV · testes test_d08_"]
        DF3["D18 · ordem sem prazo derrubava a lista<br/>teste test_d18_"]
    end
    subgraph FORA["Fora do escopo da 2.0"]
        C1["Could, para a 2.1: glosa com valor<br/>e cancelamento de OS/OFB"]
        W1["Won't, para a 3.0: fiscais por contrato, anexos,<br/>termos em PDF, e-mail e segregação de funções D21"]
        W2["Fora do escopo: publicação na nuvem"]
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
    T01 -->|"provam a correção"| D03
    T02 -->|"provam a correção"| D03
    F1 -.->|"mesmo PR"| DF1
    F2 -.->|"mesmo PR"| DF2
    F3 -.->|"mesmo PR"| DF3
    classDef fora fill:#f3f4f6,stroke:#9ca3af,stroke-dasharray:5 3
    class C1,W1,W2 fora
```

Seta cheia: uma coisa leva à outra (o problema gera a história, a história gera a regra, a regra é protegida pelos testes). Seta tracejada: defeito corrigido no mesmo PR da história. As caixas cinza, com borda tracejada, não têm ligação porque ficaram fora da Release 2.0.

## As mesmas ligações em texto

| Problema | História | Regras | Testes | Defeitos tratados junto | PR |
| --- | --- | --- | --- | --- | --- |
| Na emissão, o sistema aceitava ordem acima do saldo, com prazo no passado ou em contrato vencido | F1 · Saldo e vigência na emissão ([issue #25](https://github.com/vitorzago1/os-ofb-ceub/issues/25)) | RN-01, RN-02 e RN-03 | `test_rn01_*`, `test_rn02_*`, `test_hoje_segue_o_horario_de_brasilia`, `test_rn03_*`, `test_lista_de_contratos_mostra_comprometido_e_saldo` e `test_roteiro_demo` | D03 (a própria F1), D04, D05, D06 e D13 | [#29](https://github.com/vitorzago1/os-ofb-ceub/pull/29) |
| Na fila, cada fiscal procurava, status por status, as ordens que dependiam dele | F2 · Minhas pendências ([issue #26](https://github.com/vitorzago1/os-ofb-ceub/issues/26)) | RN-04 | `test_rn04_*` (o primeiro, parametrizado pelos 6 papéis) e `test_roteiro_demo` | D08 em parte | [#30](https://github.com/vitorzago1/os-ofb-ceub/pull/30) |
| No prazo, o prazo vencia e nenhuma tela avisava | F3 · Alerta de atraso ([issue #27](https://github.com/vitorzago1/os-ofb-ceub/issues/27)) | RN-05 | `test_rn05_*` e `test_roteiro_demo` | D18 | [#31](https://github.com/vitorzago1/os-ofb-ceub/pull/31) |

**Fora do escopo da 2.0** (Ficha 7):

| Item | Prioridade | Para quando | Motivo registrado |
| --- | --- | --- | --- |
| Glosa com valor e cancelamento de OS/OFB | Could | 2.1 | mexe no meio da esteira e precisaria devolver saldo ao contrato |
| Fiscais designados por contrato, anexos, termos em PDF, e-mail e segregação de funções (D21) | Won't | 3.0 | grandes demais para seis dias |
| Publicação na nuvem | fora do escopo | não definido | listada como fora do escopo na Ficha 7 e no [A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md) |

Os outros defeitos da Release 2.0, que não estão ligados a uma história (D01, D02 e D07 no PR #23; D11, D12, D14, D16 e a rota `/health` no PR #32, com parte do D12 no #31; D15 no roteiro do README), estão no [backlog MoSCoW](04-backlog-moscow.md) e na [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md).

Referência: SOMMERVILLE (2018), cap. 4 (Engenharia de requisitos).
