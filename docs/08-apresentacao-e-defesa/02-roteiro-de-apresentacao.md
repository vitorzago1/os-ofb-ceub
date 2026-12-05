# Roteiro de apresentação

Defesa de 07/12/2026, com os quatro integrantes falando. O texto de cada slide está em [01-slides.md](01-slides.md); a divisão por pessoa e o que cada um precisa saber responder, em [03-divisao-das-falas.md](03-divisao-das-falas.md).

**Tempo total: cerca de 15 minutos** (a soma dos tempos abaixo dá 14 min 55 s), dentro dos 15 a 20 minutos pedidos no enunciado. Depois vêm as perguntas individuais.

**Ordem das falas:**

| Ordem | Quem | Slides | Tempo | Assunto | Começa em |
| --- | --- | --- | --- | --- | --- |
| 1 | Felipe | 1 a 7 | 4 min | o problema, a jornada e a gestão do projeto | 0:00 |
| 2 | Gabriel | 8 a 14 | 4 min | processo, requisitos, projeto e rastreabilidade | 4:00 |
| 3 | Matheus | 15 a 17 | 4 min | a demonstração ao vivo e a arquitetura em camadas | 7:55 |
| 4 | Vitor | 18 e 19 | 2 min | testes, pipeline, issues e release | 11:55 |
| 5 | Felipe | 20 e 21 | 1 min | lições aprendidas e pedido de aceite | 13:55 |
| apoio | Matheus e todos | 22 e 23 | só se precisar | referências e Plano B da demonstração | — |

As falas abaixo são o texto previsto. Não precisam ser decoradas palavra por palavra, mas os números, as datas e os nomes das regras devem ser ditos como estão.

---

## Bloco 1 · Felipe

### Slide 1 · Capa — Felipe, cerca de 15 s

"Bom dia, professor. Somos o Felipe, o Gabriel, o Matheus e o Vitor. Vamos apresentar a Release 2.0 do OS/OFB, que chamamos de 'Saldo, prazos e pendências'. Eu começo pelo problema e pela gestão do projeto; o Gabriel mostra o processo e o projeto; o Matheus faz a demonstração; o Vitor mostra a qualidade e a entrega; e eu fecho com as lições e o pedido de aceite."

### Slide 2 · O problema — Felipe, cerca de 45 s

"O OS/OFB é o sistema que estudamos em sala. Ele controla os contratos de TI de um órgão público: cada ordem, de serviço ou de fornecimento de bens, passa por 12 etapas e 6 papéis até ser paga. Estudando o sistema, achamos três pontos sem controle. Primeiro: dava para emitir uma ordem acima do saldo do contrato, o que na Lei 14.133 seria executar além do contratado. Segundo: o prazo vencia e nenhuma tela avisava. Terceiro: cada fiscal precisava procurar as ordens dele no meio de todas. A Release 2.0 ataca exatamente esses três pontos, com as melhorias F1, F2 e F3."

### Slide 3 · A jornada (Ficha 1) — Felipe, cerca de 40 s

"A jornada começou no Ciclo 1, nas aulas de julho a novembro: qualidade, processos, requisitos com BPMN, projeto em camadas, implementação, teste e gestão. Em 03/11 o sistema já rodava numa máquina do grupo, e ali achamos o primeiro defeito, o do hash scrypt. O Ciclo 2 é o PI desta semana: no dia 1 a proposta, o repositório com a linha de base 1.0.0 e os 22 defeitos registrados como issues; no dia 3 o PR 0, com ambiente e pipeline; no dia 4 a construção, um pull request por tarefa, e à noite o teste de retomada e a tag 2.0.0; no domingo o ensaio; e hoje a defesa. A Ficha 1 liga cada etapa à sua evidência."

### Slide 4 · O plano (A01, A03 e A05) — Felipe, cerca de 40 s

"O Termo de Abertura fixou um objetivo SMART: publicar a versão 2.0.0 com as três melhorias, os defeitos obrigatórios corrigidos, a suíte de testes verde no pipeline e pelo menos 70% de cobertura em app.py e models.py, até 06/12. A EAP segue a regra dos 100%: todo o trabalho do grupo está nesses seis pacotes, e só ele, cada um com um dono. Estimamos com PERT, E = (O + 4M + P) ÷ 6: deu cerca de 80 horas de trabalho para 110 de capacidade: uma reserva de 38%, dentro da faixa de 30 a 50% que o Sommerville recomenda. Fora do escopo ficaram glosa com valor, cancelamento de OS, fiscais por contrato, anexos, PDF e e-mail."

Para citar: Sommerville (2018), seção 23.5, estimativas e reserva.

### Slide 5 · O cronograma (A04) — Felipe, cerca de 40 s

"O cronograma do A04 encaixa as três iterações em seis dias. Em rosa está o caminho crítico: repositório, PR 0, F1, F2 e F3, a release com o teste de retomada, os slides e o ensaio. Essas tarefas têm folga zero: um atraso nelas consome a reserva de horas e, quando ela acaba, aciona a linha de corte. Em cinza, as tarefas com folga, como BPMN e UML. Por isso a abordagem é híbrida, como a Aula 10 classifica o PI: a data e os marcos são fixos e planejados, mas o trabalho de cada dia é puxado pelo quadro Kanban (Sommerville, 23.2)."

Para citar: Sommerville (2018), seção 23.2, abordagem híbrida.

### Slide 6 · Os riscos (A07) — Felipe, cerca de 35 s

"No A07, cada risco tem causa, evento e efeito, uma exposição, que é a probabilidade vezes o efeito, uma estratégia, um dono e um indicador que dispara a ação. O maior risco é o próprio prazo, o R1, com exposição 9: a resposta é a reserva de horas e a linha de corte, nunca estender a data. O R2, a demonstração falhar, tem como contingência o slide de Plano B, com as telas da demonstração; o vídeo de reserva saiu do plano (A10, M09). E o R6, quebrar o que funcionava ao refatorar, é o motivo de os testes de caracterização terem entrado antes de mexer no código."

Para citar: Sommerville (2018), Fig. 22.3 e 22.6, tipos de risco e indicadores.

### Slide 7 · O acompanhamento (A09 e A10) — Felipe, cerca de 25 s

"No quadro Kanban, cada pessoa tem no máximo 2 itens em 'Fazendo': o Kit fala em 2 para equipes de até 3, e registramos a adaptação no A10. No burndown, a linha rosa é o que já entrou na main: ficou acima da ideal até 03/12, porque o primeiro PR esperou dois dias pela revisão. A azul é o que estava pronto em PR, com o pipeline verde. Em 04/12 a construção ficou pronta, mas esperava aprovação, o nosso risco R10. Mudamos o processo para uma conta só no GitHub, registrado no A10, e no fim da tarde tudo entrou na main. À noite vieram o teste de retomada e a release 2.0.0, e o vídeo de reserva saiu do plano, também registrado no A10: as duas linhas chegam a 8,3 horas, abaixo da ideal. Falta só o ensaio."

Passagem: Felipe chama o Gabriel.

---

## Bloco 2 · Gabriel

### Slide 8 · O processo (BPMN) — Gabriel, cerca de 40 s

"Este é o processo de fiscalização em BPMN, com uma raia para cada papel. Em rosa está o que a Release 2.0 acrescentou. Primeiro, um gateway exclusivo antes de emitir: o valor cabe no saldo do contrato e o prazo fica dentro da vigência? Se não, o gestor ajusta a ordem. Isso é a F1, regras RN-01 e RN-02. Segundo, um evento de tempo na borda da tarefa Entregar objeto: quando o prazo vence, ele abre o caminho para o gestor cobrar a contratada. A borda é tracejada porque ele não interrompe a entrega: a contratada ainda pode entregar. Isso é a F3, regra RN-05. O resto da esteira não mudou. A F2, Minhas pendências, não aparece aqui porque é uma tela, não uma atividade do processo; ela está nos casos de uso."

Para citar: OMG (2011), BPMN 2.0; Lei 14.133/2021, arts. 124 e 125 (alteração do contrato) e art. 162 (multa de mora).

### Slide 9 · Os requisitos (Ficha 7) — Gabriel, cerca de 35 s

"Cada melhoria virou uma história de usuário, com critérios de aceitação no formato Dado, Quando, Então. Esta é a da F1. O critério já diz qual é o teste: num contrato com R$ 50.000 de saldo, uma OS de R$ 50.000,01 não pode ser gravada. Na Ficha 7 priorizamos com MoSCoW: as três melhorias e os defeitos D01 a D08 eram obrigatórios; os defeitos de tela e a rota de saúde, importantes; glosa com valor e cancelamento de OS ficaram como desejáveis, para a 2.1; e fiscais por contrato, anexos, PDF, e-mail e a segregação de funções ficaram fora desta entrega, para a 3.0."

Para citar: Vazquez e Simões (2016), regras de negócio e histórias; Sommerville (2018), cap. 4, priorização de requisitos.

### Slide 10 · Casos de uso (UML) — Gabriel, cerca de 35 s

"No diagrama de casos de uso, em rosa, estão os três casos novos. 'Validar saldo e vigência' é incluído, com include, em 'Emitir OS/OFB': toda emissão passa por ele. Essa é a F1. 'Consultar pendências' serve a todos os papéis, e cada um vê só o que depende dele: é a F2. 'Acompanhar ordens atrasadas' é do gestor e do administrador, pelo painel e pelo filtro: é a F3. Os outros quatro casos já existiam: gerenciar contratos, que ganhou a RN-03, registrar etapa da esteira, exportar relatórios e consultar auditoria."

Para citar: Dennis, Wixom e Roth (2014), modelagem; Sommerville (2018), cap. 5, modelagem de sistemas.

### Slide 11 · A máquina de estados (UML) — Gabriel, cerca de 30 s

"A máquina de estados da ordem é a mesma da versão 1.0: 12 estados, de Emitida até Paga, e três voltas. Na não conformidade e na não aderência, a ordem vai para Demanda de correção e volta ao recebimento provisório quando a contratada entrega a correção. Na pendência documental, ela fica em Regularidades até a documentação chegar. A Release 2.0 não mexeu na esteira: ela valida a entrada, com a F1, e conta o atraso enquanto a ordem está em Emitida, com a F3. Cada transição tem um papel dono, e um teste confere a matriz papel por status."

### Slide 12 · O modelo de dados (ADR-003) — Gabriel, cerca de 30 s

"O modelo de dados tem 5 tabelas, as mesmas da versão 1.0: contrato, ordem, evento da esteira, usuário e auditoria. Um contrato tem várias ordens, e cada ordem tem vários eventos. A Release 2.0 não criou tabela nem coluna: saldo, atraso e pendência são calculados na hora da consulta, a partir do que já está gravado. Um valor guardado pode ficar desatualizado se alguém esquecer de atualizá-lo; calculado, ele está sempre certo, e com esse volume custa pouco. Essa decisão é o ADR-003."

### Slide 13 · As telas novas — Gabriel, cerca de 30 s

"Estas são as três telas novas, já funcionando com os dados de demonstração. Na F1, o formulário recusa a ordem acima do saldo e diz o motivo: 'Valor excede o saldo de R$ 5.000,00'. Na F2, cada papel tem a sua tela Minhas pendências, com o total no menu. Na F3, a ordem vencida ganha o selo 'Atrasada há 3 dias', e o painel conta as atrasadas. O Matheus vai mostrar tudo isso ao vivo daqui a pouco."

### Slide 14 · A rastreabilidade (Ficha 3) — Gabriel, cerca de 35 s

"A matriz de rastreabilidade da Ficha 3 liga cada requisito ao código e aos testes. Por exemplo, a RN-01, o valor dentro do saldo, está na função validar_emissao, do services.py, e é protegida por cinco testes que levam rn01 no nome; dá para rodar todos com pytest -k rn01. Eles entraram no PR #29, que só foi aceito com o pipeline verde. No total são 5 regras de negócio, todas com teste, 15 defeitos tratados e nenhum teste sem requisito. Com a matriz, dá para ver o impacto de uma mudança antes de fazê-la."

Para citar: Sommerville (2018), cap. 4, rastreabilidade de requisitos (Ficha 5).

Passagem: Gabriel chama o Matheus para a demonstração.

---

## Bloco 3 · Matheus

### Slide 15 · A demonstração — Matheus, cerca de 2 min 20 s, ao vivo

Antes de começar: o banco foi recriado no dia com `flask --app app seed`, e há duas janelas abertas, a normal logada como `gestor` e a anônima logada como `fiscaltec`. A preparação completa está em [04-demonstracao.md](04-demonstracao.md).

"Agora vamos ver o sistema funcionando. Passo 1: como gestor, abro Contratos. O CT-002 vale R$ 100.000 e já tem R$ 95.000 comprometidos; sobram R$ 5.000 de saldo. Passo 2: tento emitir uma OS de R$ 6.000 nesse contrato. O sistema bloqueia e diz o motivo: valor excede o saldo de R$ 5.000. Nada foi gravado. Passo 3: a mesma OS, agora de R$ 1.000, mas com prazo depois do fim do contrato. Também é bloqueada, pela vigência. Essa é a F1. Passo 4: no painel, o cartão Atrasadas mostra 1. Clico e a lista filtrada mostra a OS-2026-001, atrasada há 3 dias, que a contratada ainda não entregou. Essa é a F3. Passo 5: nesta outra janela estou como fiscal técnico. Em Minhas pendências aparecem só as ordens que esperam por mim; o menu mostra 2. Registro 'Avaliação conforme' na OS-2026-002, com a evidência 'Rede testada em todas as salas do bloco B.' A ordem vai para o fiscal administrativo, sai da minha lista e o contador cai para 1. Essa é a F2."

- A evidência precisa ter pelo menos 5 letras.
- Se algo falhar: dizer "vou mostrar pelas telas gravadas" e ir ao último slide (Plano B, slide 23).

### Slide 16 · A arquitetura (ADR-001 e ADR-002) — Matheus, cerca de 50 s

"Por dentro, o sistema é um monólito Flask em três camadas, que é a decisão do ADR-001. A mudança de arquitetura desta release está no meio: as regras de negócio saíram do app.py e foram para dois módulos que não conhecem o Flask, o workflow.py e o services.py. Esse é o ADR-002. Antes, a regra de quem pode agir em cada status estava repetida em duas rotas; agora fica num lugar só e é usada em três: na tela da ordem, na rota que registra a etapa e em Minhas pendências. Como as funções recebem a data de hoje como parâmetro, o teste escolhe a data e não depende do relógio. E para mexer sem quebrar, os testes de caracterização entraram antes da refatoração, no PR #28: eles passaram no código antigo e no novo."

Para citar: Sommerville (2018), cap. 6, arquitetura em camadas; Pressman e Maxim (2021), modularidade; Feathers (2004), testes de caracterização.

### Slide 17 · As decisões (Ficha 6) — Matheus, cerca de 50 s

"As três decisões que mais pesam estão registradas em ADRs, cada um com contexto, alternativas e consequências. O ADR-001 mantém o Flask e o SQLite num monólito em camadas: trocar de framework ou de banco no meio do ciclo não resolvia o problema e custava caro. É também a decisão mais difícil de reverter, porque mexeria em modelos, rotas e testes. O ADR-002 é a camada de serviço que acabei de mostrar. O ADR-003 calcula saldo e atraso na hora, sem coluna nova: um saldo guardado poderia ficar desatualizado se uma rota esquecesse de atualizá-lo, e a soma em Decimal evita o erro de centavos do SQLite, que guarda número com ponto flutuante."

Para citar: Sommerville (2018), cap. 6 e cap. 9; o formato dos ADRs é o de Nygard (2011).

Passagem: "Agora passo para o Vitor, que mostra a qualidade e a entrega."

---

## Bloco 4 · Vitor

### Slide 18 · A qualidade — Vitor, cerca de 1 min

"Eu cuidei da qualidade, do ambiente e da entrega. A cada push na main e a cada pull request, o pipeline do GitHub Actions instala o projeto do zero em Python 3.12 e roda todos os testes. São 95 testes, e todos passam. A cobertura total é de 93%, contando linhas e ramos. O plano pedia pelo menos 70% em app.py e models.py: o app.py está em 90% e o models.py em 100%. As regras de negócio, no services.py e no workflow.py, estão com 100%."

Para citar: Sommerville (2018), cap. 8, teste de software; Polo (2020), técnicas de casos de teste.

### Slide 19 · A entrega (Sommerville, cap. 25) — Vitor, cerca de 1 min

Ter abertas no navegador, nesta ordem: a aba Actions, a issue 1 e a página da release.

"Os 22 defeitos que achamos viraram issues no GitHub, com rótulo de severidade. Este, a issue 1, do hash scrypt no macOS, eu encontrei rodando o sistema em 03/11. Ele foi fechado pelo pull request 23, que fixou o Python 3.12, isolou os testes e criou o pipeline. Cada mudança entrou na main por um pull request, e só com o pipeline verde. Na 2.0 tratamos 15 dos 22 defeitos; os outros continuam abertos para as próximas versões. A versão 2.0.0 está publicada, com notas de versão, e o sistema sobe do zero seguindo só o README: testamos isso em 04/12, num clone novo, e ele subiu em 14 segundos. Esse teste foi feito com a ferramenta, e não por outra equipe; está registrado como a mudança M08. Isso segue o capítulo 25 do Sommerville: controle de versão, construção, gerência de mudanças e lançamento."

Passagem: Vitor devolve para o Felipe.

---

## Bloco 5 · Felipe

### Slide 20 · As lições aprendidas (A12) — Felipe, cerca de 35 s

"Registramos as lições no A12 no dia em que aconteceram, com fato, causa e ação. A primeira: no PR 0, o revisor clicou em Merge achando que estava aprovando, e em 04/12 cinco PRs foram juntados sem aprovação e fora de ordem; a documentação ficou de fora e voltou por um PR novo. O código estava certo nas duas vezes. A ação: o grupo passou a usar uma conta só no GitHub, a do Vitor, que junta de baixo para cima e só com o pipeline verde. A segunda: três PRs ficaram vermelhos só por formatação, com todos os testes passando. O código foi formatado, e o PR 24 tira a checagem de formatação do pipeline; os testes continuam. A terceira apareceu preparando esta apresentação: a trilha da ordem trocava etapas gravadas no mesmo instante. Corrigimos com um desempate e um teste novo."

Para citar: Sommerville (2018), seção 23.2.2 (A12).

### Slide 21 · O encerramento (A11) — Felipe, cerca de 25 s

"Para fechar: o Termo de Abertura definiu o sucesso como prazo cumprido, critérios de aceitação atendidos, pipeline verde e o aceite do professor. Os três primeiros estão aqui, com evidência no repositório, e o registro está no A11. Por isso pedimos o seu aceite da Release 2.0. Obrigado! Estamos à disposição para as perguntas."

Para citar: Sommerville (2018, p. 607), critérios de sucesso. As notas do slide também citam o PMBOK (PMI, 2025) para o encerramento; a referência completa está em [06-referencias.md](06-referencias.md).

---

## Slides de apoio

### Slide 22 · Referências — não é apresentado

Usar se o professor perguntar qual autor sustenta uma escolha:

| Escolha | Autor e obra |
| --- | --- |
| Arquitetura em camadas | Sommerville (2018), cap. 6 |
| Abordagem híbrida | Sommerville (2018), seção 23.2 |
| Estimativas e reserva | Sommerville (2018), seção 23.5 |
| Testes | Sommerville (2018), cap. 8, e Polo (2020) |
| Priorização | Sommerville (2018), cap. 4 |
| Configuração e release | Sommerville (2018), cap. 25 |
| Histórias e regras de negócio | Vazquez e Simões (2016) |
| Modelagem | Dennis, Wixom e Roth (2014) |
| Testes de caracterização | Feathers (2004) |
| Formato dos ADRs | Nygard (2011) |
| OS e OFB | IN SGD/ME 94/2022, art. 2º |
| Saldo e multa de mora | Lei 14.133/2021, arts. 124, 125 e 162 |

A lista completa está em [06-referencias.md](06-referencias.md).

### Slide 23 · Plano B — Matheus, só se a demonstração falhar

Usar no lugar da demonstração ao vivo, no mesmo tempo (cerca de 2 min). Começar com: "Vou mostrar pelas telas que capturamos, com os mesmos dados." Depois seguir os números das telas.

1. "O CT-002 vale R$ 100.000 e já tem R$ 95.000 comprometidos; sobram R$ 5.000 de saldo."
2. "Uma OS de R$ 6.000 nesse contrato é recusada com o aviso 'Valor excede o saldo de R$ 5.000,00', e nada é gravado."
3. Sem tela: "Uma OS de R$ 1.000 com prazo depois do fim do contrato também é recusada, com o aviso 'O prazo passa do fim da vigência do contrato'. Essa é a F1."
4. "No painel, o cartão Atrasadas mostra 1; na lista, a OS-2026-001 tem o selo 'Atrasada há 3 dias', porque a contratada ainda não entregou; com o filtro 'Só atrasadas', só ela aparece. Essa é a F3."
5. "O fiscal técnico vê em Minhas pendências só as 2 ordens que esperam por ele, e o menu mostra o total; quando ele registra a avaliação, a ordem sai da lista e a etapa entra na trilha, com quem fez e a hora. Essa é a F2."

Ao terminar, voltar para o slide 16 (arquitetura) e seguir normalmente.
