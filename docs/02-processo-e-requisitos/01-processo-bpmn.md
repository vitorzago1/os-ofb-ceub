# Processo de fiscalização da OS/OFB: antes e depois (BPMN)

Este documento mostra o processo de fiscalização de uma OS/OFB, da emissão ao pagamento, em dois momentos: como era na v1.0.0 (as-is) e como ficou na Release 2.0 (to-be). A diferença entre os dois é o que a Release 2.0 mudou no processo.

**Como ler os diagramas.** Cada raia (caixa) é um papel. Retângulo é tarefa, círculo é evento e losango é gateway exclusivo: uma pergunta com uma saída para cada resposta. Nos dois processos, as tarefas de avaliação de qualidade e de recebimento definitivo podem ser feitas pelo fiscal técnico ou pelo requisitante; por isso os dois dividem uma raia.

**Por que Mermaid, e não Bizagi.** A rubrica pede BPMN em "Bizagi ou similar". Os diagramas foram feitos em Mermaid porque ele é texto: fica versionado no Git junto com o código, muda no mesmo pull request que muda a regra, e o GitHub desenha o diagrama direto na página, sem instalar nada. O preço é que o Mermaid não tem os símbolos oficiais do BPMN, então a notação é simplificada, como explicado acima.

## As-is: o processo na v1.0.0

```mermaid
flowchart TB
    subgraph G["Gestor do contrato"]
        ini(("Início")) --> emitir["Emitir OS/OFB"]
        glosa["Verificar glosa/sanção"] --> fat["Autorizar faturamento"]
    end
    subgraph C["Contratada"]
        entregar["Entregar objeto"]
        corrigir["Corrigir e entregar de novo"]
        nf["Registrar nota fiscal"]
    end
    subgraph F["Fiscal técnico ou requisitante"]
        rp["Recebimento provisório"] --> aq["Avaliar qualidade"] --> gw2{"Conforme?"}
        rd["Recebimento definitivo"]
    end
    subgraph A["Fiscal administrativo"]
        aa["Avaliar aderência"] --> gw3{"Aderente?"}
        reg["Comprovar regularidades"] --> gw4{"Regular?"}
        pagar["Registrar pagamento"] --> fim((("Paga")))
    end
    emitir --> entregar --> rp
    gw2 -->|sim| aa
    gw2 -->|não| corrigir
    gw3 -->|sim| rd
    gw3 -->|não| corrigir
    corrigir --> rp
    rd --> glosa
    fat --> nf --> reg
    gw4 -->|"não: pendência documental"| reg
    gw4 -->|sim| pagar
```

Os três problemas que a Release 2.0 ataca:

1. A tarefa **Emitir OS/OFB** não confere nada: dá para emitir acima do valor do contrato, com prazo no passado ou num contrato vencido (defeito D03).
2. O **prazo** da entrega existe, mas nenhum ponto do processo reage quando ele vence.
3. Cada papel precisa procurar, entre todas as ordens, as que dependem dele.

Cada problema virou uma história: F1, F3 e F2, nessa ordem ([mapa de requisitos](02-mapa-de-requisitos.md)).

## To-be: o processo na Release 2.0

```mermaid
flowchart TB
    subgraph G["Gestor do contrato"]
        ini(("Início")) --> prep["Preparar OS/OFB"] --> gw1{"Valor dentro do saldo<br/>e prazo na vigência?"}
        gw1 -->|não| ajustar["Ajustar ordem"] --> gw1
        gw1 -->|sim| emitir["Emitir OS/OFB"]
        cobrar["Cobrar contratada e<br/>registrar ocorrência"] --> oc((("Ocorrência<br/>registrada")))
        glosa["Verificar glosa/sanção"] --> fat["Autorizar faturamento"]
    end
    subgraph C["Contratada"]
        entregar["Entregar objeto"]
        timer(("⏱ Prazo<br/>vencido"))
        corrigir["Corrigir e entregar de novo"]
        nf["Registrar nota fiscal"]
    end
    subgraph F["Fiscal técnico ou requisitante"]
        rp["Recebimento provisório"] --> aq["Avaliar qualidade"] --> gw2{"Conforme?"}
        rd["Recebimento definitivo"]
    end
    subgraph A["Fiscal administrativo"]
        aa["Avaliar aderência"] --> gw3{"Aderente?"}
        reg["Comprovar regularidades"] --> gw4{"Regular?"}
        pagar["Registrar pagamento"] --> fim((("Paga")))
    end
    emitir --> entregar --> rp
    entregar -.- timer
    timer -.-> cobrar
    gw2 -->|sim| aa
    gw2 -->|não| corrigir
    gw3 -->|sim| rd
    gw3 -->|não| corrigir
    corrigir --> rp
    rd --> glosa
    fat --> nf --> reg
    gw4 -->|"não: pendência documental"| reg
    gw4 -->|sim| pagar
    classDef novo fill:#fde7f3,stroke:#be185d,stroke-width:2px
    classDef tempo fill:#fff,stroke:#be185d,stroke-width:2px,stroke-dasharray:5 3
    class prep,gw1,ajustar,cobrar,oc novo
    class timer tempo
```

O que mudou, em rosa no diagrama:

| Elemento BPMN | Onde | Regra | Como aparece no sistema |
| --- | --- | --- | --- |
| Gateway exclusivo "Valor dentro do saldo e prazo na vigência?" | raia do gestor, antes de "Emitir OS/OFB" | RN-01 e RN-02 (F1) | o formulário de emissão recusa a ordem e diz o motivo, como "Valor excede o saldo de R$ 5.000,00." |
| Evento de tempo de borda, não interruptivo, "Prazo vencido" | preso à tarefa "Entregar objeto" | RN-05 (F3) | a ordem ganha o selo "Atrasada há N dias", entra no contador do painel e no filtro "Só atrasadas" |
| Tarefa "Cobrar contratada e registrar ocorrência" | raia do gestor | RN-05 (F3) | o gestor acha a ordem pelo painel; a cobrança em si continua fora do sistema |

O evento de prazo é **não interruptivo** (borda tracejada no BPMN): quando o prazo vence, a tarefa "Entregar objeto" continua aberta e a contratada ainda pode entregar. O evento só abre, em paralelo, o caminho da cobrança.

"Minhas pendências" (F2) não aparece no BPMN porque não é uma atividade do processo: é uma tela que mostra a cada papel as tarefas da sua raia. Ela está no diagrama de casos de uso, na pasta do [projeto do sistema](../03-projeto-do-sistema/README.md).

**Base legal.** Emitir acima do saldo seria executar além do valor contratado sem a alteração formal que a lei exige (Lei 14.133/2021, arts. 124 e 125). O atraso injustificado sujeita a contratada a multa de mora (art. 162). Os recebimentos provisório e definitivo estão no art. 140.

Referências: OBJECT MANAGEMENT GROUP. *Business Process Model and Notation (BPMN)*, versão 2.0, 2011. SOMMERVILLE (2018), cap. 5 (Modelagem de sistemas).
