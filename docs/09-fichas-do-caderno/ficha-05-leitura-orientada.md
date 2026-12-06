# Ficha 5 · Leitura orientada por decisão

**Ficha 5 de 10** · Tema: leitura orientada por decisão · Responsável: Gabriel · Situação em 04/12/2026

*Sair da opinião e chegar à fundamentação.*

**Autor:** Ian Sommerville.

**Obra, edição, editora e ano:** *Engenharia de software*, 10. ed., Pearson Education do Brasil, 2018.

**Capítulo ou seção consultada:** cap. 4, Engenharia de requisitos, na parte sobre mudança e gerenciamento de requisitos (rastreabilidade). Apoio: cap. 8, Teste de software.

**Conceito identificado:** rastreabilidade de requisitos. Gerenciar requisitos inclui registrar a ligação de cada requisito com outros requisitos, com o projeto e com o código. É essa ligação que permite avaliar o impacto de uma mudança antes de fazê-la.

**Conceito com minhas palavras:** cada regra precisa de um "endereço". Se eu sei qual função implementa a RN-02 e quais testes conferem a RN-02, consigo responder, antes de mexer, o que pode quebrar e como vou saber que não quebrou. Sem essa ligação, mudar uma regra é adivinhar.

**Decisão do projeto relacionada:** dar um código a cada regra de negócio da Release 2.0 (RN-01 a RN-05) e a cada defeito (D01 a D22), e usar esse código no nome dos testes (`test_rn01_...`, `test_d04_...`). A ligação regra → código → teste → PR fica na [Ficha 3](ficha-03-matriz-de-rastreabilidade.md) e na [matriz completa](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md), e a maior parte dos testes de uma regra roda com `pytest -k rn02`.

**Alternativa considerada e motivo do descarte:** deixar os requisitos só como histórias nas issues, sem código e sem ligação com os testes. Foi descartada porque não responde à pergunta "qual requisito este teste protege?": seria preciso ler cada teste para descobrir. Também não mostraria quais regras críticas estão sem teste, como a segregação de funções (D21).

**Critério usado para escolher:** conseguir avaliar o impacto de uma mudança e provar a cobertura de cada regra com o menor esforço. Pôr um código no nome do teste não custa nada e torna a matriz verificável por qualquer pessoa.

**Evidência esperada após a decisão:** toda linha da matriz aponta para testes que existem e passam no pipeline; `pytest -k rnXX` roda os testes que levam o código da regra XX, e os poucos que ficaram sem o código no nome (como `test_hoje_segue_o_horario_de_brasilia`, da RN-02) estão listados na matriz; a matriz mostra também o que ficou sem teste, como o D21.

Referência: SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Obra indicada no plano de ensino.
