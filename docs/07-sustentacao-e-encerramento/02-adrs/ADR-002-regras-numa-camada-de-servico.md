# ADR-002: regras de negócio numa camada de serviço, testável sem navegador

Aceita em 02/12/2026.

## Contexto

Na `v1.0.0`, a regra de quem pode fazer o quê em cada status (o dicionário `TRANSITIONS`) ficava dentro do `app.py`, e a mesma checagem aparecia repetida em duas rotas: a tela da ordem e a rota que registra a etapa. A Release 2.0 trazia mais regras: saldo e vigência (F1), pendências por papel (F2) e atraso (F3).

Testar uma regra pela rota exige login, formulário, banco e ler o HTML da resposta. Um teste assim é lento e, quando falha, não diz qual regra quebrou.

## Decisão

Tirar as regras do `app.py` e colocar em dois módulos que não conhecem o Flask:

- `workflow.py`: o `TRANSITIONS`, a função `acoes_permitidas(status, papel)` e os nomes por extenso de status, papéis e ações.
- `services.py`: saldo, validação da emissão e da edição do contrato, atraso, a data de hoje no horário de Brasília e a formatação em reais.

As rotas só chamam essas funções e mostram o resultado. As funções recebem a data de hoje como parâmetro, então o teste escolhe a data e não depende do relógio.

Na arquitetura em camadas, cada camada usa só a de baixo e pode ser trocada sem reescrever as outras (SOMMERVILLE, 2018, cap. 6). Pressman e Maxim (2021) tratam a modularidade e a separação por interesses como conceitos de projeto: um módulo com uma responsabilidade só é mais fácil de entender, testar e mudar. E para mexer em código sem testes sem quebrar, Feathers (2004) recomenda escrever antes testes de caracterização, que registram o comportamento atual.

## Alternativas

1. Deixar as regras nas rotas. Descartada: a regra da esteira já estava repetida, e a F2 ia precisar dela num terceiro lugar.
2. Colocar as regras como métodos dos modelos (`Contract.saldo()`). Descartada: mistura a regra com o mapeamento do banco e obriga a criar objetos do banco para testar uma conta.

## Consequências

Pontos bons:

- Os testes de regra rodam sem navegador e sem banco, em milissegundos, e cobrem `services.py` e `workflow.py` inteiros.
- A regra da esteira fica num lugar só e é usada em três: tela da ordem, rota de transição e Minhas pendências.
- Mudar uma regra (por exemplo, o prazo de correção previsto para a 2.1) mexe numa função e no teste dela.

Pontos de atenção:

- Mover código pode quebrar o que funcionava. Por isso os testes de caracterização entraram antes da mudança, no mesmo PR (#28), e passam no `app.py` antigo e no novo. Eles conferem o fluxo de "emitida" a "paga", as três voltas da esteira e quem pode agir em cada status.
- São mais arquivos para quem chega. O README explica a estrutura.

## Referências

SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Cap. 6 (Projeto de arquitetura).

PRESSMAN, Roger S.; MAXIM, Bruce R. *Engenharia de software*: uma abordagem profissional. 9. ed. Porto Alegre: AMGH, 2021.

FEATHERS, Michael C. *Working effectively with legacy code*. Upper Saddle River: Prentice Hall, 2004.
