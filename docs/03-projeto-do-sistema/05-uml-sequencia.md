# UML · Sequência: emitir OS/OFB com validação de saldo

Mostra, na ordem em que acontecem, as chamadas entre as partes do sistema quando o gestor emite uma OS/OFB. É o caminho da F1 (RN-01 e RN-02): antes de gravar, a rota pergunta ao `services.py` se o valor cabe no saldo do contrato e se o prazo está dentro da vigência. No [BPMN to-be](../02-processo-e-requisitos/01-processo-bpmn.md), esse passo é o gateway "Cabe no saldo e na vigência?".

O diagrama está em Mermaid, e o GitHub o desenha direto na página.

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
    alt contrato vencido, valor acima do saldo ou prazo fora da vigência
        S-->>R: ["Valor excede o saldo de R$ 5.000,00."]
        R-->>G: formulário de novo, com o aviso. Nada é gravado.
    else dentro do saldo e da vigência
        S-->>R: [] (nenhum erro)
        R->>B: grava a ServiceOrder e o WorkflowEvent "emitir"
        R->>B: grava o AuditLog "CREATE"
        R-->>G: abre a ordem com "OS/OFB emitida."
    end
```

## O que observar

- O formulário (`OrderForm`) confere só o formato dos campos, como valor finito e com 2 casas (D04). Quem decide se a ordem pode ser emitida é o `services.py`, que não conhece o Flask (ADR-002).
- O saldo é calculado na hora, com a soma em `Decimal` (ADR-003). Nenhum saldo fica guardado no banco.
- Com erro, nada é gravado. Sem erro, três registros são gravados juntos: a ordem, o primeiro evento da trilha e o registro de auditoria.
- O diagrama mostra só o caminho do saldo e da vigência. Antes de gravar, a rota também confere se o número da OS/OFB já existe (D06).
- Com o contrato vencido, o único aviso é "Contrato vencido em dd/mm/aaaa: não pode receber ordem nova.".
- O diagrama começa no envio do formulário (POST). Antes disso, ao abrir o formulário, a rota já chama `saldo()` de cada contrato para mostrar o saldo na lista de escolha.
- O aviso do exemplo é o da demonstração: uma OS de R$ 6.000,00 no CT-002/2026, que tem R$ 5.000,00 de saldo.

Os testes `test_rn01_emissao_acima_do_saldo_nao_grava_e_mostra_o_aviso` e `test_rn01_emissao_dentro_do_saldo_grava` percorrem os dois caminhos do `alt` (ver a [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md)).

Referências: SOMMERVILLE (2018), cap. 5 (Modelagem de sistemas); DENNIS, WIXOM e ROTH (2014), sequência.
