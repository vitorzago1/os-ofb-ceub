# Ficha 5 · Leitura orientada por decisão

Responsável: Gabriel. Preenchida em 04/12/2026.

- Autor: Ian Sommerville.
- Obra, edição, editora e ano: *Engenharia de software*, 10. ed., Pearson Education do Brasil, 2018.
- Capítulo ou seção consultada: cap. 4, Engenharia de requisitos, na parte de gerenciamento de requisitos (rastreabilidade). De apoio, o cap. 8, Teste de software.
- Conceito identificado: rastreabilidade de requisitos. Gerenciar requisitos inclui registrar a ligação de cada requisito com o projeto e com o código, e é essa ligação que deixa avaliar o impacto de uma mudança antes de fazer.
- Conceito com nossas palavras: cada regra precisa de um "endereço". Se a gente sabe qual função implementa a regra da vigência e quais testes conferem essa regra, dá para saber, antes de mexer, o que pode quebrar e como vai saber que não quebrou.
- Decisão do projeto relacionada: dar um código a cada regra da Release 2.0 e a cada defeito, e usar esse código no nome dos testes (`test_rn01_...`, `test_d04_...`). A ligação regra, código, teste e PR fica na [Ficha 3](ficha-03-matriz-de-rastreabilidade.md) e na matriz completa.
- Alternativa considerada e motivo do descarte: deixar os requisitos só como histórias nas issues, sem ligação com os testes. Descartada porque não responde "qual requisito este teste protege?" sem ler teste por teste, e não mostra quais regras críticas estão sem teste.
- Critério usado para escolher: conseguir avaliar o impacto de uma mudança com o menor esforço. Pôr um código no nome do teste não custa nada e qualquer pessoa consegue conferir a matriz.
- Evidência esperada depois da decisão: toda linha da matriz aponta para testes que existem e passam no pipeline, `pytest -k rn02` roda quase todos os testes da regra da vigência (o único sem o código no nome está listado na matriz), e a matriz mostra também o que ficou sem teste, como a segregação de funções.
