# ADR-002: regras de negócio numa camada de serviço, testável sem navegador

- **Status:** aceita
- **Data:** 02/12/2026
- **Ficha:** 6 (registro de decisão de arquitetura)

## Contexto e problema

Na `v1.0.0`, a regra de quem pode fazer o quê em cada status (o dicionário `TRANSITIONS`) ficava dentro do `app.py`. A mesma checagem aparecia repetida em duas rotas: a tela da ordem e a rota que registra a etapa. As funcionalidades da Release 2.0 trazem mais regras: saldo e vigência (F1), pendências por papel (F2) e atraso (F3).

Testar uma regra pela rota exige login, formulário, banco e a leitura do HTML da resposta. Um teste assim é lento e, quando falha, não diz qual regra quebrou.

## Decisão

Tirar as regras do `app.py` e colocá-las em dois módulos que não conhecem o Flask:

- `workflow.py`: o `TRANSITIONS`, a função `acoes_permitidas(status, papel)` e os nomes por extenso de status, papéis e ações.
- `services.py`: `saldo(contrato)`, `validar_emissao(contrato, valor, prazo, hoje)`, `validar_edicao_contrato(...)`, `esta_atrasada(ordem, hoje)`, `dias_de_atraso(...)`, `hoje_brasilia()` e a formatação em reais.

As rotas só chamam essas funções e mostram o resultado. As funções recebem a data de hoje como parâmetro; assim, o teste escolhe a data e não depende do relógio.

## Alternativas analisadas

1. **Deixar as regras nas rotas.** Descartada: a regra da esteira já estava repetida, e a F2 precisaria dela num terceiro lugar.
2. **Colocar as regras como métodos dos modelos** (`Contract.saldo()`). Descartada: mistura a regra com o mapeamento do banco e obriga a criar objetos do banco para testar uma conta.

## Justificativa

Na arquitetura em camadas, cada camada usa apenas os serviços da camada de baixo, e uma camada pode ser trocada sem reescrever as outras (Sommerville, 2018, cap. 6, Projeto de arquitetura). Pressman e Maxim (2021, conceitos de projeto) tratam a modularidade e a separação por interesses como conceitos de projeto: um módulo com uma responsabilidade só é mais fácil de entender, testar e mudar. Para mexer num código sem testes sem quebrá-lo, Feathers (2004) recomenda escrever antes testes de caracterização, que registram o comportamento atual.

## Consequências positivas

- Os testes de regra rodam sem navegador e sem banco, em milissegundos. `services.py` e `workflow.py` têm 100% de cobertura.
- A regra da esteira fica num lugar só e é usada em três: tela da ordem, rota de transição e Minhas pendências.
- Uma mudança de regra (por exemplo, o prazo de correção da 2.1) mexe em uma função e no teste dela.

## Riscos e consequências negativas

- Mover código pode quebrar o que funcionava. Por isso os testes de caracterização entraram antes da mudança, no mesmo PR (#28): eles passam no `app.py` antigo (commit `337e77a`) e no novo (commit `31587ce`).
- São mais arquivos para quem chega ao projeto. O README explica a estrutura.

## Como a decisão é verificada

- `pytest tests/test_caracterizacao.py`: o fluxo de "emitida" a "paga", as três voltas da esteira e a matriz papel × status × ação continuam iguais.
- Cobertura de 100% em `services.py` e `workflow.py` no relatório do pipeline.

## Referências

- SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Cap. 6 (Projeto de arquitetura).
- PRESSMAN, Roger S.; MAXIM, Bruce R. *Engenharia de software: uma abordagem profissional*. 9. ed. Porto Alegre: AMGH, 2021. Conceitos de projeto.
- FEATHERS, Michael C. *Working effectively with legacy code*. Upper Saddle River: Prentice Hall, 2004. Testes de caracterização antes de mudar código sem testes.
