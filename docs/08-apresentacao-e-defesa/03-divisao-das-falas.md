# Divisão das falas

Quem apresenta o quê, por quanto tempo, e o que cada um precisa estar pronto para responder. A divisão segue as responsabilidades do [A06](../06-gerenciamento-do-projeto/A06-raci.md). Na arguição, porém, o professor pode perguntar a qualquer um sobre qualquer parte (critério 8 do enunciado). Por isso cada um estuda também a parte do par de apoio. Desde 05/12, o ensaio é individual: cada um ensaia a própria fala sozinho ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M11; risco R7 do [A07](../06-gerenciamento-do-projeto/A07-riscos.md)).

**Data.** O plano é apresentar os quatro juntos em 07/12. No sorteio de 10/11, o Felipe, o Gabriel e o Matheus ficaram em 14/12; se o professor pedir para seguir o sorteio, cada um apresenta a própria parte da tabela abaixo na sua data (M10).

## Quem fala o quê

| Pessoa | Slides | Tempo | Assunto | Responde por (A06) | Par de apoio |
| --- | --- | --- | --- | --- | --- |
| Felipe | 1 a 8, 23 e 24 | cerca de 6 min 15 s (5 min 5 s + 1 min 10 s) | o problema, o objetivo, a jornada, a gestão do projeto, as lições e o pedido de aceite | Kit A01 a A12, quadro, cronograma, riscos, status e burndown; Fichas 1, 2, 9 e 10 | Gabriel |
| Gabriel | 9 a 14 (e 26, se perguntarem) | cerca de 3 min 50 s | processo em BPMN (duas partes), requisitos, casos de uso, modelo de dados e rastreabilidade; máquina de estados no apoio | BPMN, histórias e MoSCoW, rastreabilidade, UML, modelo de dados, protótipo e teste de retomada; Fichas 3, 5 e 7 | Felipe |
| Matheus | 15 a 18 (e 27, se precisar) | cerca de 4 min 20 s (demonstração de 2 min 20 s) | as telas novas, a demonstração ao vivo, a arquitetura em camadas e os ADRs | F1, F2 e F3, camada de serviço, correção dos defeitos, ADRs e demonstração; Ficha 6 | Vitor |
| Vitor | 19 a 22 | cerca de 3 min 10 s | testes, pipeline, issues, release, sustentação e o que fica para depois | ambiente reproduzível, pipeline, testes e cobertura, issues, release e roteiro de retomada; Fichas 4 e 8 | Matheus |

Os textos das falas estão no [roteiro de apresentação](02-roteiro-de-apresentacao.md).

## O que todos precisam saber

Qualquer integrante pode receber estas perguntas:

- **O que fazem F1, F2 e F3:** saldo e vigência na emissão (RN-01 a RN-03), Minhas pendências (RN-04) e alerta de atraso (RN-05).
- **Os números:** 95 testes, 93% de cobertura, 15 dos 22 defeitos tratados, `v2.0.0` publicada em 04/12/2026, retomada em 14 segundos.
- **Como a IA foi usada:** o grupo escolheu o tema, as regras e as prioridades; o código e os documentos foram feitos com o Claude Code, pela conta do Vitor ([README](../../README.md), "Uso de inteligência artificial"; [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M03). Desde 04/12 só a conta do Vitor junta os PRs, com o pipeline verde (M06).
- **Quem fez o teste de retomada:** a ferramenta de IA, num clone novo, em 04/12, e não outra equipe (M08).
- **Um autor para a própria parte:** o "Para citar" de cada slide no [roteiro](02-roteiro-de-apresentacao.md), o slide 25 (referências) e o arquivo de [referências](06-referencias.md).
- **Se não souber:** "Não sei responder com segurança agora; posso conferir e trazer depois." Nunca inventar um número ou uma regra.

As perguntas mais prováveis, com resposta e evidência, estão em [05-perguntas-e-respostas.md](05-perguntas-e-respostas.md).

## Felipe · gestão, abertura e fechamento

Precisa estar pronto para responder:

- **Plano contra o real:** o PR 0 entrou na `main` em 03/12 (o plano era 02/12) e F1, F2 e F3 entraram juntas em 04/12. O burndown do [A09](../06-gerenciamento-do-projeto/A09-status-e-burndown.md) mostra a diferença. O vídeo de reserva, que estava no sábado, saiu do plano em 04/12 (A10, M09).
- **Por que abordagem híbrida, e não sprints:** a data e os marcos eram fixos; sprints não cabem em seis dias. O trabalho do dia é puxado pelo quadro Kanban (Sommerville, 2018, seção 23.2; [gestão](../06-gerenciamento-do-projeto/README.md)).
- **Estimativa:** PERT, E = (O + 4M + P) ÷ 6; 79,6 h estimadas para 110 h de capacidade, reserva de 38%, dentro da faixa de 30% a 50% (Sommerville, 2018, p. 640; [A05](../06-gerenciamento-do-projeto/A05-estimativas.md)).
- **Riscos:** o R1 (prazo) tem a maior exposição, 9; cada risco tem dono e indicador ([A07](../06-gerenciamento-do-projeto/A07-riscos.md); Sommerville, 2018, Fig. 22.3 e 22.6).
- **Por que a `main` não foi protegida:** na época o repositório era privado, e a regra que trava o merge sem aprovação exigia GitHub Pro; por isso virou um combinado do grupo (M02), e o combinado falhou duas vezes (L1). Desde a M06, só a conta do Vitor junta, e só com o pipeline verde.
- **O que se perdeu com a conta única:** a revisão por outra pessoa no GitHub. Ela passou para a arguição, em que cada um explica a sua parte (M06 e M11).
- **A quarta linha do aceite (retomada):** o teste foi feito com a ferramenta, num clone novo, e não por outra equipe (M08).
- **Critério de sucesso:** prazo, critérios de aceitação, pipeline verde e aceite do professor (Sommerville, 2018, p. 607; [A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md) e [A11](../06-gerenciamento-do-projeto/A11-termo-de-aceite.md)).

## Gabriel · processo, requisitos e projeto

Precisa estar pronto para responder:

- **Base legal do BPMN:** emitir acima do saldo seria alterar o contrato sem formalizar (Lei 14.133/2021, arts. 124 e 125); o atraso sujeita a contratada a multa de mora (art. 162); os recebimentos provisório e definitivo estão no art. 140 ([processo em BPMN](../02-processo-e-requisitos/01-processo-bpmn.md)).
- **Onde está o BPMN completo:** no [processo em BPMN](../02-processo-e-requisitos/01-processo-bpmn.md), em BPMN 2.0: a parte 1 (emissão até a aderência) no antes e no depois, e a parte 2 (recebimento definitivo até o pagamento), que não mudou. O documento tem a legenda dos símbolos e uma tabela que liga cada tarefa ao botão e ao status do sistema.
- **Por que o BPMN tem duas partes e não mostra só a mudança:** o processo inteiro tem 12 passos e não cabia legível numa figura; o evento de link "A" liga as duas. Mostrar o processo todo deixa claro onde a F1 e a F3 entram, e a F2 não aparece porque é uma tela, não uma atividade.
- **Símbolos que podem perguntar:** o losango com X é o gateway exclusivo (só uma saída é seguida); o relógio tracejado preso na borda de "Entregar objeto" é um evento de tempo não interruptivo (o prazo vence, mas a entrega continua possível e abre o caminho da cobrança); a contratada é uma raia, e não outro pool, porque age dentro do sistema.
- **As outras duas histórias:** F2, "como fiscal técnico, quero ver numa tela só as ordens que esperam uma ação minha"; F3, "como gestor do contrato, quero ver quais ordens passaram do prazo sem entrega, para cobrar a contratada".
- **Autores dos requisitos:** Vazquez e Simões (2016), regras de negócio e histórias; Sommerville (2018), cap. 4, priorização.
- **Casos de uso:** o diagrama completo tem os oito casos ([casos de uso](../03-projeto-do-sistema/03-uml-casos-de-uso.md)); também há [classes](../03-projeto-do-sistema/04-uml-classes.md) e [sequência](../03-projeto-do-sistema/05-uml-sequencia.md). Desde a 2.0, a contratada não acessa contratos nem relatórios (D08, em parte). Fiscais são o técnico, o requisitante e o administrativo.
- **Máquina de estados:** a matriz papel × status é conferida por `test_matriz_papel_status_acao`; o fluxo completo, por `test_fluxo_completo_de_emitida_ate_paga`; as três voltas, por `test_as_tres_voltas_da_esteira`. O administrador pode executar todas as transições: é o defeito D21, que ficou para a 3.0.
- **Modelo de dados:** o saldo é somado em `Decimal` no Python porque o SQLite guarda o valor como ponto flutuante; o teste `test_rn01_saldo_soma_centavos_sem_erro_de_arredondamento` confere. As datas e horas são gravadas em UTC e mostradas no horário de Brasília (D11) ([modelo de dados](../03-projeto-do-sistema/02-modelo-de-dados.md)).
- **Rastreabilidade:** o requisito crítico ainda sem teste é a segregação de funções (D21); a regra e o teste entram com o vínculo entre usuário e contrato, na 3.0. Quem mantém a matriz é o Gabriel; o Vitor confere, na revisão, se cada teste novo leva o código da regra no nome ([matriz](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md); [Ficha 5](../09-fichas-do-caderno/ficha-05-leitura-orientada.md)).

## Matheus · demonstração e arquitetura

Precisa estar pronto para responder:

- **A demonstração:** preparação, os cinco passos e o Plano B estão em [04-demonstracao.md](04-demonstracao.md). O mesmo roteiro roda no teste `test_roteiro_demo`.
- **Telas:** as sete capturas estão nas [telas da Release 2.0](../03-projeto-do-sistema/07-prototipo-de-interface.md). Elas foram tiradas do sistema pronto, depois do código, e não como protótipo antes dele (lição L5).
- **O que saiu das rotas:** a decisão (pode emitir? quem age? está atrasada?). As rotas ainda leem os modelos direto para listar e gravar ([arquitetura](../03-projeto-do-sistema/01-arquitetura.md)).
- **Autores da arquitetura:** Sommerville (2018), cap. 6, arquitetura em camadas, e cap. 9, evolução; Pressman e Maxim (2021), modularidade; Feathers (2004), testes de caracterização; Nygard (2011), formato dos ADRs.
- **Decisão mais difícil de reverter:** o ADR-001, porque trocar banco ou framework mexeria em modelos, rotas e testes ([ADR-001](../07-sustentacao-e-encerramento/02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md)).
- **Como a refatoração não quebrou nada:** os testes de caracterização entraram no PR #28 antes da mudança e passam no `app.py` antigo (commit `337e77a`) e no novo (commit `31587ce`) ([ADR-002](../07-sustentacao-e-encerramento/02-adrs/ADR-002-regras-numa-camada-de-servico.md)).
- **Por que calcular o saldo, e não guardar:** um saldo guardado pode ficar desatualizado se uma rota esquecer de atualizá-lo ([ADR-003](../07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md)).

## Vitor · qualidade e entrega

Precisa estar pronto para responder:

- **Que cobertura é essa:** de linha e de ramo; o pipeline roda o pytest com a opção de ramos ligada.
- **Os testes originais:** os 3 testes da `v1.0.0` continuam passando, agora com um banco em memória criado para cada teste (defeito D02).
- **O sistema está pronto para produção?** Não, é didático. As limitações estão no [README](../../README.md): senhas de demonstração na tela de login (D22), sem segregação de funções (D21) e SQLite, que não aguenta muitos usuários gravando ao mesmo tempo.
- **Outra equipe conseguiria continuar?** O README e o [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md) explicam como subir do zero, voltar uma versão e quem sabe o quê. O teste de 04/12, num clone novo, levou 14 segundos; foi feito com a ferramenta, não por outra equipe (M08).
- **Issues:** 22 defeitos registrados com rótulo de severidade; 15 tratados na 2.0 (o D08 em parte); os outros 7 ficam para a 2.1 e a 3.0 ([documentação da release](../07-sustentacao-e-encerramento/01-documentacao-da-release.md)).
- **Release e rollback:** a `v2.0.0-rc1` virou `v2.0.0` depois do teste de retomada; para voltar, `git checkout v2.0.0-rc1` ou `v1.0.0`, e o mesmo banco funciona nas duas ([roteiro de retomada, seção 7](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#7-rollback-e-recuperação)).
- **Saúde do sistema:** `GET /health` confere o banco e mostra a versão; responde 503 se o banco cair ([Ficha 8](../09-fichas-do-caderno/ficha-08-prontidao-para-release.md)).
- **Risco de sustentação mais crítico:** a configuração insegura por padrão (D22), registrada para a 2.1 ([Ficha 4](../09-fichas-do-caderno/ficha-04-clinica-de-sustentacao.md)).
- **Autores:** Sommerville (2018), cap. 8 (teste), cap. 9 (evolução) e cap. 25 (gerenciamento de configuração); Polo (2020), técnicas de casos de teste.
