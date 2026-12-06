# Roteiro de apresentação

Defesa de 07/12/2026, com os quatro integrantes falando. O texto de cada slide está em [01-slides.md](01-slides.md); a divisão por pessoa e o que cada um precisa saber responder, em [03-divisao-das-falas.md](03-divisao-das-falas.md). As mesmas falas estão nas notas de cada slide.

**Tempo total: cerca de 17 minutos e meio** (a soma dos tempos abaixo dá 17 min 35 s), dentro dos 15 a 20 minutos pedidos no enunciado. Depois vêm as perguntas individuais.

**Ordem das falas:**

| Ordem | Quem | Slides | Tempo | Assunto | Começa em |
| --- | --- | --- | --- | --- | --- |
| 1 | Felipe | 1 a 8 | 5 min 5 s | o problema, o objetivo, a jornada e a gestão do projeto | 0:00 |
| 2 | Gabriel | 9 a 14 | 3 min 50 s | processo em BPMN, requisitos, casos de uso, dados e rastreabilidade | 5:05 |
| 3 | Matheus | 15 a 18 | 4 min 20 s | as telas, a demonstração ao vivo, a arquitetura e os ADRs | 8:55 |
| 4 | Vitor | 19 a 22 | 3 min 10 s | testes, versionamento, release, sustentação e o que fica para depois | 13:15 |
| 5 | Felipe | 23 e 24 | 1 min 10 s | lições aprendidas e pedido de aceite | 16:25 |
| apoio | Matheus e todos | 25 a 27 | só se precisar | referências, máquina de estados e Plano B da demonstração | — |

As falas abaixo são um texto de apoio, do jeito que a gente fala, e não precisam ser decoradas. Os números, as datas e os nomes das regras devem ser ditos como estão. Onde aparece "Se perguntarem", é material para a arguição, não para a fala.

---

## Bloco 1 · Felipe

### Slide 1 · Capa — Felipe, cerca de 20 s

"Bom dia, professor. A gente é o Felipe, o Gabriel, o Matheus e o Vitor, e vai apresentar a versão 2.0 do OS/OFB, que a gente chamou de 'Saldo, prazos e pendências'. Eu começo com o problema e a parte de gestão. Depois o Gabriel mostra o processo e os requisitos, o Matheus faz a demonstração e explica a arquitetura, o Vitor fala dos testes e da entrega, e no final eu volto pra fechar. Tudo o que a gente vai mostrar está no repositório, que é esse link aqui embaixo."

### Slide 2 · O problema — Felipe, cerca de 45 s

"O OS/OFB é aquele sistema que a gente usou em sala. Ele controla contratos de TI de um órgão público: cada ordem de serviço ou de fornecimento passa por 12 etapas e por 6 papéis até ser paga. Quando a gente foi estudar o sistema, achou três buracos. O primeiro: dava pra emitir uma ordem maior que o saldo do contrato, ou com prazo no passado, ou num contrato vencido. Pela Lei 14.133, isso é executar além do que foi contratado. O segundo: o prazo vencia e nenhuma tela avisava. E o terceiro: cada fiscal tinha que procurar as ordens dele no meio de todas. A versão 2.0 ataca esses três pontos, com as melhorias F1, F2 e F3."

Se perguntarem: OS é ordem de serviço e OFB é ordem de fornecimento de bens (IN SGD/ME 94/2022, art. 2º).

Para citar: IN SGD/ME 94/2022, art. 2º (o que são OS e OFB); Lei 14.133/2021, arts. 124 e 125.

### Slide 3 · Objetivo e escopo (A01) — Felipe, cerca de 40 s

"O objetivo ficou escrito no Termo de Abertura, o A01: publicar a versão 2.0.0 até 06/12, com as três melhorias, os defeitos obrigatórios corrigidos e todos os testes passando no pipeline, com pelo menos 70% de cobertura no app.py e no models.py. Do lado esquerdo está o que entrou. Do lado direito, o que a gente deixou de fora de propósito: glosa com valor, cancelamento de ordem, fiscal por contrato, anexos, PDF, e-mail e a segregação de funções. Isso tudo mexe no meio da esteira e não cabia em seis dias, então ficou para as próximas versões."

Se perguntarem do critério de sucesso: prazo, critérios de aceitação, pipeline verde, grupo coeso e aceite do professor (Sommerville, 2018, p. 607).

Para citar: Vargas (2018), Termo de Abertura; Sommerville (2018, p. 607), critérios de sucesso.

### Slide 4 · A jornada (Ficha 1) — Felipe, cerca de 45 s

"A jornada começou no Ciclo 1. De julho a novembro, nas aulas, a gente passou pelas etapas U1 a U7, que estão na Ficha 1: visão geral, processos, requisitos, projeto, implementação, teste e gestão. No dia 3 de novembro o sistema já rodava numa máquina do grupo, e foi aí que apareceu o primeiro defeito, o do hash scrypt no Mac. O Ciclo 2 é esta semana. No dia 1 veio a proposta, o repositório e os 22 defeitos virando issues; no dia 3, o PR 0, com o ambiente e o pipeline; e no dia 4 a construção, um PR por tarefa, terminando com a tag 2.0.0. No sábado a gente revisou os documentos, no domingo ensaiou, e hoje é a defesa. Embaixo estão as decisões que mais pesaram no caminho; cada uma tem um registro no repositório."

Se perguntarem como o código foi feito: o grupo escolheu o tema, as regras e as prioridades, e a execução foi feita com a ferramenta de IA, pela conta do Vitor (A10, M03; README, 'Uso de inteligência artificial').

### Slide 5 · EAP e estimativa (A03 e A05) — Felipe, cerca de 35 s

"Pra dividir o trabalho a gente montou a EAP, o A03, com seis pacotes, e cada pacote tem um dono. Eu fiquei com a gestão e com a defesa; o Gabriel com requisitos e projeto; o Matheus com a evolução do sistema; e o Vitor com a qualidade e a sustentação. Pra estimar, usamos PERT: otimista, mais quatro vezes o mais provável, mais o pessimista, dividido por seis. Deu uns 80 horas de trabalho pra 110 de capacidade do grupo. Sobra uma reserva de 38%, que fica dentro da faixa de 30 a 50% que o Sommerville recomenda."

Se perguntarem: a EAP segue a regra dos 100% (Vargas, 2018); a reserva é calculada sobre a estimativa: (110 − 79,6) ÷ 79,6 ≈ 38% (Sommerville, 2018, p. 640).

Para citar: Vargas (2018), EAP e regra dos 100%; Sommerville (2018), seção 23.5 e p. 640, estimativas e reserva.

### Slide 6 · Cronograma (A04) — Felipe, cerca de 40 s

"Esse é o cronograma do A04, com as datas que a gente planejou no dia 1. Em rosa está o caminho crítico, as tarefas sem folga: se uma delas atrasa, a entrega atrasa junto. Em cinza estão as que tinham folga, como o BPMN e o plano. Na coluna da direita está o que aconteceu de verdade. O PR 0 atrasou um dia, porque ficou esperando revisão, e as três melhorias, o teste de retomada e a versão 2.0.0 saíram todas no dia 4, antes do planejado. O vídeo de reserva foi cancelado. A abordagem que a gente escolheu é híbrida: data e marcos fixos e planejados, e as tarefas num quadro Kanban. Se atrasasse, a regra era cortar escopo, e não mudar a data."

Se perguntarem: caminho crítico A → B → F → H → J → K → M → N → P → R → T; a I, a L, a Q e a S também ficaram sem folga (A04). Abordagem híbrida: Sommerville (2018), seção 23.2.

Para citar: Sommerville (2018), seção 23.2, abordagem híbrida.

### Slide 7 · Riscos (A07) — Felipe, cerca de 35 s

"No A07 cada risco tem causa, evento e efeito, a exposição, que é probabilidade vezes efeito, uma estratégia, um dono e um indicador, que é o sinal combinado de que o risco está acontecendo. O maior é o R1, o próprio prazo, com exposição 9: a resposta é a reserva de horas e cortar escopo se precisar, nunca a data. Dois riscos aconteceram de verdade: o R1, porque a gente ficou acima da linha ideal até o dia 3, e o R10, os PRs esperando aprovação no dia 4. O R4 provavelmente também: a gente não anotou quem rodou os testes até o dia 2, e o Gabriel só entrou no repositório no dia 3. A causa foi resolvida no PR 0, com o Python 3.12 fixo. E o R6, quebrar o que funcionava, é o motivo de termos escrito os testes de caracterização antes de mexer no código."

A tabela completa tem dez riscos. Tipos e indicadores: Sommerville (2018), Fig. 22.3 e 22.6.

Para citar: Sommerville (2018), p. 610 e Fig. 22.3, 22.5 e 22.6, tipos de risco, estratégias e indicadores.

### Slide 8 · Burndown e mudanças (A09 e A10) — Felipe, cerca de 45 s

"O acompanhamento ficou no A09, num burndown. A linha cinza é o ideal: as 70 horas caindo por igual até domingo. A rosa é o que já tinha entrado na main, e a roxa é o que já estava em pull request aberto. Até o dia 3 a gente ficou acima da linha, porque o PR 0 ficou esperando revisão: foi o risco R1 acontecendo. No dia 4 a construção saiu toda e a linha caiu pra 8 horas, que é o que sobra pro ensaio e pro envio no AVA. Do lado direito estão as mudanças registradas no A10. As principais foram simplificar o Git e depois usar uma conta só pra juntar os PRs, deixar uma parte do D08 pra 3.0, fazer o teste de retomada com a ferramenta de IA em vez de outra equipe, e tirar o vídeo de reserva. Nenhuma delas aumentou o escopo."

Se perguntarem do valor agregado: em 05/12, às 19h30, o valor planejado e o agregado estavam em 62,1 h, IDP 1,00; no dia 4 o IDP chegou a 1,15, porque coisas planejadas para o dia 5 já estavam prontas. O custo real não foi medido, porque o grupo não registrou horas (A09). Burndown e acompanhamento: Sommerville (2018), seção 23.2.2.

Para citar: Sommerville (2018), seção 23.2.2, acompanhamento do progresso.

---

## Bloco 2 · Gabriel

### Slide 9 · Processo em BPMN, parte 1 — Gabriel, cerca de 1 min

"Esse é o processo de fiscalização inteiro, desenhado em BPMN. Ele ficou grande, então a gente dividiu em duas partes. Cada faixa é um papel: gestor do contrato, contratada, fiscal técnico ou requisitante, e fiscal administrativo. Começa com o gestor preparando a ordem. Em rosa está o que a 2.0 colocou. Antes de emitir tem esse losango com X, que é um gateway exclusivo: cabe no saldo e na vigência? Se não, o gestor ajusta e tenta de novo; se sim, emite. Isso é a F1. Aí a contratada entrega, o fiscal técnico faz o recebimento provisório e avalia a qualidade. Se não estiver conforme, volta pra contratada corrigir. Se estiver, o fiscal administrativo avalia a aderência ao contrato, com a mesma volta. Esse relógio tracejado na borda do 'Entregar objeto' é o prazo vencido. Ele não interrompe a entrega, só abre, ao mesmo tempo, o caminho do gestor cobrar a contratada: isso é a F3. O círculo com a letra A leva pra parte 2."

Se perguntarem: a anotação mostra que o recebimento provisório é só do fiscal técnico. A versão antiga (as-is) e a tabela que liga cada tarefa ao botão do sistema estão em docs/02-processo-e-requisitos/01-processo-bpmn.md. Base legal: Lei 14.133/2021, arts. 124 e 125 (alteração do contrato) e art. 162 (multa de mora). Notação: OMG (2011), BPMN 2.0.

Para citar: OMG (2011), BPMN 2.0; Lei 14.133/2021, arts. 124 e 125 (alteração do contrato) e art. 162 (multa de mora).

### Slide 10 · Processo em BPMN, parte 2 — Gabriel, cerca de 35 s

"A parte 2 não mudou na 2.0, mas mostra o processo até o fim. Depois do recebimento definitivo, o gestor verifica se tem glosa ou sanção, e essa anotação mostra que o fiscal administrativo também pode fazer isso. Depois o gestor autoriza o faturamento, a contratada registra a nota fiscal e o fiscal administrativo confere as regularidades. Se faltar documento, a ordem fica nesse laço de pendência documental; se estiver tudo em dia, ele registra o pagamento e a ordem fica paga. A F2, Minhas pendências, não aparece no BPMN porque é uma tela, e não uma atividade: ela mostra pra cada papel as tarefas que estão esperando por ele."

Se perguntarem: em todo passo o sistema pede uma evidência escrita e grava a trilha e a auditoria; isso vale para todas as tarefas e por isso não foi desenhado onze vezes. O administrador pode fazer qualquer passo e por isso não tem raia própria.

Para citar: OMG (2011), BPMN 2.0; Lei 14.133/2021, art. 140 (recebimentos provisório e definitivo).

### Slide 11 · Requisitos e prioridade (Ficha 7) — Gabriel, cerca de 40 s

"Cada melhoria virou uma história de usuário, com critério de aceitação no formato Dado, Quando, Então. Essa aqui é a da F1. O critério já diz como testar: num contrato com 50 mil de saldo, uma ordem de 50 mil e um centavo não pode ser gravada. Na Ficha 7 a gente priorizou com MoSCoW. Must: as três melhorias e os defeitos D01 a D08. Should: os defeitos de tela e a rota de saúde, que entraram, e três defeitos de segurança, que ficaram pra 2.1. Could: glosa com valor e cancelamento de ordem, também pra 2.1. E Won't, que é 'agora não': fiscal por contrato, anexos, PDF, e-mail e segregação de funções, pra 3.0."

As outras histórias: F2, 'como fiscal técnico, quero ver numa tela só as ordens que esperam uma ação minha'; F3, 'como gestor do contrato, quero ver quais ordens passaram do prazo sem entrega, para cobrar a contratada'. Autores: Vazquez e Simões (2016); Sommerville (2018), cap. 4.

Para citar: Vazquez e Simões (2016), histórias e regras de negócio; Sommerville (2018), cap. 4, priorização.

### Slide 12 · Casos de uso (UML) — Gabriel, cerca de 30 s

"No diagrama de casos de uso, os atores são os papéis do sistema, e em rosa estão os três casos novos, um pra cada melhoria. 'Validar saldo e vigência' está ligado com include em 'Emitir OS/OFB', porque toda emissão passa por ele: é a F1. 'Consultar pendências' serve a todos os papéis: é a F2. E 'Acompanhar ordens atrasadas' é do gestor e do administrador: é a F3. Os outros cinco casos já existiam na versão 1.0."

Se perguntarem: os diagramas de classes, de sequência e de estados estão em docs/03-projeto-do-sistema/. Desde a 2.0 a contratada não acessa contratos, relatórios nem o CSV (D08 em parte).

Para citar: Dennis, Wixom e Roth (2014), casos de uso; Sommerville (2018), cap. 5, modelagem de sistemas.

### Slide 13 · Modelo de dados (ADR-003) — Gabriel, cerca de 30 s

"O modelo de dados tem cinco tabelas, as mesmas da versão 1.0. Um contrato tem várias ordens, e cada ordem tem vários eventos na trilha. A gente não criou nenhuma tabela nem coluna: saldo, atraso e pendência são calculados na hora, a partir do que já está gravado. Um saldo guardado podia ficar desatualizado se alguma rota esquecesse de atualizar; calculado, ele está sempre certo. Essa decisão é o ADR-003."

Se perguntarem: o saldo é somado em Decimal no Python porque o SQLite guarda o valor como ponto flutuante (teste test_rn01_saldo_soma_centavos_sem_erro_de_arredondamento). As datas são gravadas em UTC e mostradas no horário de Brasília (D11). O diagrama completo está em docs/03-projeto-do-sistema/02-modelo-de-dados.md.

Para citar: Dennis, Wixom e Roth (2014), modelo de dados; o ADR-003 segue o formato de Nygard (2011).

### Slide 14 · Rastreabilidade (Ficha 3) — Gabriel, cerca de 35 s

"A matriz de rastreabilidade, da Ficha 3, liga cada requisito ao código e aos testes. Por exemplo, a RN-01, de não passar do saldo, está na função validar_emissao do services.py e tem cinco testes com rn01 no nome, então dá pra rodar todos com pytest -k rn01. Eles entraram no PR 29, que só foi pra main com o pipeline verde. No total, as cinco regras têm teste e os 15 defeitos tratados também. Só um requisito crítico ainda não tem teste: a segregação de funções, que nem existe no sistema e fica pra 3.0. Com a matriz dá pra saber o que pode quebrar antes de mudar uma regra. Agora o Matheus mostra o sistema."

Alguns testes não têm o código no nome, como test_hoje_segue_o_horario_de_brasilia (RN-02); por isso a matriz é a lista completa. Ela está em docs/01-jornada-evidenciada/02-matriz-de-rastreabilidade.md.

Para citar: Sommerville (2018), cap. 4, rastreabilidade de requisitos (Ficha 5).

---

## Bloco 3 · Matheus

### Slide 15 · As telas novas — Matheus, cerca de 30 s

"Antes da demonstração, essas são as três telas novas. Na F1, o formulário de emissão recusa a ordem acima do saldo e explica o motivo. Na F2, cada papel tem a tela Minhas pendências, com o total no menu. E na F3, a ordem vencida ganha o selo 'Atrasada há N dias', e o painel conta quantas estão atrasadas. Agora vou mostrar isso funcionando."

As sete capturas, com a explicação de cada uma, estão em docs/03-projeto-do-sistema/07-prototipo-de-interface.md.

### Slide 16 · Demonstração ao vivo — Matheus, cerca de 2 min 20 s

Antes: o banco foi recriado no dia com flask --app app seed; duas janelas abertas em http://127.0.0.1:5000, a normal com o gestor e a anônima com o fiscaltec. Fala: "Agora vamos ver o sistema funcionando. Passo 1: como gestor, abro Contratos. O CT-002 vale 100 mil e já tem 95 mil comprometidos, então sobram 5 mil de saldo. Passo 2: tento emitir uma OS de 6 mil nesse contrato. O sistema bloqueia e diz o motivo: valor excede o saldo de 5 mil. E nada foi gravado. Passo 3: a mesma OS, agora de mil reais, mas com prazo depois do fim do contrato. Também é bloqueada, agora pela vigência. Essa é a F1. Passo 4: no painel, o cartão Atrasadas mostra 1. Clico, e a lista já vem filtrada com a OS-2026-001, atrasada há 3 dias, que a contratada ainda não entregou. Essa é a F3. Passo 5: nessa outra janela eu estou como fiscal técnico. Em Minhas pendências aparecem só as ordens que esperam por mim, e o menu mostra 2. Registro 'Avaliação conforme' na OS-2026-002, com a evidência 'Rede testada em todas as salas do bloco B.'. A ordem vai pro fiscal administrativo, sai da minha lista e o contador cai pra 1. Essa é a F2." A evidência precisa ter pelo menos 5 letras. Se algo falhar: dizer "vou mostrar pelas telas que a gente capturou" e ir ao slide 27 (Plano B).

### Slide 17 · Arquitetura (ADR-001 e ADR-002) — Matheus, cerca de 45 s

"Por dentro, o sistema continua sendo um monólito Flask, em três camadas: essa é a decisão do ADR-001. A mudança grande da 2.0 está no meio: as regras de negócio saíram do app.py e foram pra dois módulos que não dependem do Flask, o workflow.py e o services.py. Esse é o ADR-002. Antes, a regra de quem pode agir em cada status estava repetida em duas rotas; agora está num lugar só. E como as funções recebem a data de hoje como parâmetro, o teste escolhe a data e não depende do relógio. Pra mexer sem quebrar, os testes de caracterização vieram antes, no PR 28: eles passaram no código antigo e no novo."

Autores: Sommerville (2018), cap. 6; Pressman e Maxim (2021); Feathers (2004), testes de caracterização. Se perguntarem: as rotas ainda leem os modelos para listar e gravar; o que saiu delas foi a decisão (pode emitir? quem age? está atrasada?).

Para citar: Sommerville (2018), cap. 6, arquitetura em camadas; Pressman e Maxim (2021), modularidade; Feathers (2004), testes de caracterização.

### Slide 18 · Decisões de arquitetura (ADRs e Ficha 6) — Matheus, cerca de 45 s

"As três decisões que mais pesaram estão registradas como ADR, com contexto, alternativas e consequências. O ADR-001 mantém Flask e SQLite: trocar de framework ou de banco no meio do ciclo não resolvia o problema e custava caro. É a decisão mais difícil de desfazer. O ADR-002 é a camada de regras que eu acabei de mostrar. E o ADR-003 calcula saldo e atraso na hora, sem coluna nova, e soma em Decimal pra não perder centavo. Na revisão final a gente percebeu que o painel e o relatório ainda somam direto no SQL, só pra exibir o total, e isso ficou anotado no ADR como exceção. Agora passo pro Vitor."

Formato dos ADRs: Nygard (2011). Eles estão em docs/07-sustentacao-e-encerramento/02-adrs/.

Para citar: Nygard (2011), formato dos ADRs; Sommerville (2018), cap. 6 e cap. 9.

---

## Bloco 4 · Vitor

### Slide 19 · Qualidade e testes — Vitor, cerca de 55 s

"Eu cuidei do ambiente, dos testes e da entrega. A cada push na main e a cada pull request, o GitHub Actions instala o projeto do zero em Python 3.12 e roda todos os testes. São 95 testes, todos passando, com 93% de cobertura, contando linhas e ramos. A meta do plano era 70% no app.py e no models.py: o app.py está com 90 e o models.py com 100. As regras, no services.py e no workflow.py, estão com 100%. A última execução na main foi a do merge do PR 42, e na revisão de sábado a gente rodou de novo na máquina, com o mesmo resultado."

Se perguntarem: a v1.0.0 tinha 3 testes; agora cada teste usa um banco em memória (D02). As 3 execuções vermelhas do histórico foram no passo de formatação, e os testes nem chegaram a rodar (L2).

Para citar: Sommerville (2018), cap. 8, teste de software; Polo (2020), técnicas de casos de teste.

### Slide 20 · Versionamento e release — Vitor, cerca de 55 s

"Os 22 defeitos que a gente achou viraram issues no GitHub, com rótulo de severidade e de prioridade. Por exemplo, a issue 1, do hash scrypt no Mac, que eu achei rodando o sistema em novembro. Ela foi fechada pelo PR 23, o PR 0, que fixou o Python 3.12, isolou os testes e criou o pipeline. Cada tarefa teve o seu pull request, e na main só entra com o pipeline verde. Na 2.0 a gente tratou 15 dos 22 defeitos, sendo o D08 só em parte; os outros sete ficam pras próximas versões. A versão 2.0.0 está publicada no GitHub, com tag e notas de versão. Os links estão aqui no slide."

Se perguntarem: até o PR #42 foram 17 PRs (#23, #24 e #28 a #42). Sommerville (2018), cap. 25: controle de versão, construção, gerência de mudanças e lançamento. Ter abertas no navegador: a aba Actions, a issue #1 e a página da release.

Para citar: Sommerville (2018), cap. 25, gerenciamento de configuração; Humble e Farley (2010), entrega contínua.

### Slide 21 · Sustentação (Fichas 4 e 8) — Vitor, cerca de 40 s

"Pra outra pessoa conseguir assumir o sistema, a gente deixou quatro coisas: o README, com instalação, demonstração e limitações conhecidas; o CHANGELOG e as notas da versão; os três ADRs; e o roteiro de retomada. O roteiro foi testado no dia 4, num clone novo, seguindo só o README, e o sistema subiu em 14 segundos. Esse teste foi feito com a ferramenta de IA, e não por outra equipe; isso está registrado na mudança M08. O que falta é o aceite do professor, que é o que a gente vai pedir no final."

Se perguntarem: a verificação de saúde é a rota /health, que responde a versão 2.0.0.

Para citar: Sommerville (2018), cap. 9, evolução de software; Humble e Farley (2010).

### Slide 22 · Entregue e próximos passos — Vitor, cerca de 40 s

"Pra deixar claro o que foi entregue e o que fica pra depois: na versão 2.0.0 estão as três melhorias, 15 defeitos tratados, o pipeline com os testes e a documentação. Pra 2.1 ficam os defeitos de segurança e alguns pequenos, como o clique duplo que grava duas vezes, e também glosa com valor e cancelamento de ordem. Pra 3.0 ficam as mudanças maiores: ligar a contratada aos contratos dela, que é o resto do D08, fiscal por contrato e segregação de funções. Tudo isso está no backlog e no CHANGELOG. Agora o Felipe fecha."

Para citar: Sommerville (2018), cap. 9, evolução de software.

---

## Bloco 5 · Felipe

### Slide 23 · Lições aprendidas (A12) — Felipe, cerca de 45 s

"No A12 a gente registrou as lições com fato, causa e ação. A primeira: no PR 0, o colega clicou em Merge achando que estava aprovando, e no dia 4 isso se repetiu em cinco PRs. A ação foi usar uma conta só pra juntar os PRs, de baixo pra cima e com o pipeline verde. A segunda: três PRs ficaram vermelhos só por formatação, e os testes nem chegaram a rodar; então a gente tirou a checagem de estilo do pipeline. A terceira é uma pra repetir: escrever os testes de caracterização antes de refatorar. E a quarta é uma pra evitar: os diagramas foram feitos depois do código, quando deviam ter guiado a construção."

Se perguntarem por que a main não foi protegida: na época o repositório era privado e a regra exigia GitHub Pro; virou um combinado do grupo, que falhou duas vezes. O que se perdeu com a conta única: a revisão por outra pessoa no GitHub; ela passou para o ensaio.

Para citar: Sommerville (2018), seção 23.2.2; Feathers (2004), na L4.

### Slide 24 · Encerramento e pedido de aceite (A11) — Felipe, cerca de 25 s

"Pra fechar: o Termo de Abertura definiu sucesso como prazo cumprido, critérios de aceitação atendidos, pipeline verde, grupo coeso e o aceite do professor. Os três primeiros estão aqui, com a evidência no repositório; o grupo coeso o senhor vê agora, nas perguntas pra cada um; e o registro de tudo está no A11. Por isso a gente pede o seu aceite da versão 2.0. Obrigado! Agora a gente fica à disposição pras perguntas."

Se perguntarem pela retomada: foi feita com a ferramenta, num clone novo, e não por outra equipe (M08). Referências: Sommerville (2018, p. 607) para os critérios de sucesso; PMBOK (PMI, 2025) para o encerramento.

Para citar: Sommerville (2018, p. 607), critérios de sucesso; PMI (2025), encerramento do projeto.

---

## Slides de apoio

### Slide 25 · Referências — não é apresentado

Slide de apoio, não é apresentado. Use se o professor perguntar qual autor sustenta uma escolha. Camadas: Sommerville, cap. 6. Abordagem híbrida: Sommerville, 23.2. Estimativas e reserva: Sommerville, 23.5. Testes: Sommerville, cap. 8, e Polo (2020). Priorização: Sommerville, cap. 4. Configuração e release: Sommerville, cap. 25. Histórias e regras de negócio: Vazquez e Simões (2016). Modelagem: Dennis, Wixom e Roth (2014). BPMN: OMG (2011). Testes de caracterização: Feathers (2004). Entrega contínua e pipeline: Humble e Farley (2010). Formato dos ADRs: Nygard (2011). Termo de Abertura e EAP: Vargas (2018). Encerramento: PMBOK (PMI, 2025). OS e OFB: IN SGD/ME 94/2022, art. 2º. Saldo e multa de mora: Lei 14.133/2021, arts. 124, 125 e 162. A lista completa, com onde cada obra é usada, está em docs/08-apresentacao-e-defesa/06-referencias.md.

A lista completa, em ABNT, está em [06-referencias.md](06-referencias.md).

### Slide 26 · Máquina de estados (UML) — Gabriel, se perguntarem

Slide de apoio (Gabriel), se perguntarem pela máquina de estados. "A máquina de estados da ordem é a mesma da versão 1.0: 12 estados, de Emitida até Paga, e três voltas. Na não conformidade e na não aderência, a ordem vai pra Demanda de correção e volta ao recebimento provisório quando a contratada entrega a correção. Na pendência documental, ela fica em Regularidades até os documentos chegarem. A 2.0 não mexeu na esteira: ela valida a entrada, com a F1, e conta o atraso enquanto a ordem está em Emitida, com a F3." Testes: test_matriz_papel_status_acao, test_fluxo_completo_de_emitida_ate_paga e test_as_tres_voltas_da_esteira. O administrador pode executar todas as transições (D21, para a 3.0).

Para citar: Sommerville (2018), cap. 5, modelos de estado.

### Slide 27 · Plano B da demonstração — Matheus, só se a demonstração falhar

MATHEUS, só se a demonstração ao vivo falhar (o mesmo tempo, cerca de 2 min). Comece com: "Vou mostrar pelas telas que a gente capturou, com os mesmos dados." Depois siga os números. 1: o CT-002 vale 100 mil e já tem 95 mil comprometidos; sobram 5 mil de saldo. 2: uma OS de 6 mil nesse contrato é recusada com o aviso 'Valor excede o saldo de R$ 5.000,00', e nada é gravado. 3, sem tela: uma OS de mil reais com prazo depois do fim do contrato também é recusada, com o aviso 'O prazo passa do fim da vigência do contrato'. Essa é a F1. 4: no painel, o cartão Atrasadas mostra 1; na lista, a OS-2026-001 tem o selo 'Atrasada há 3 dias'; com o filtro 'Só atrasadas', só ela aparece. Essa é a F3. 5: o fiscal técnico vê em Minhas pendências só as 2 ordens que esperam por ele; quando registra a avaliação, a ordem sai da lista e a etapa entra na trilha, com quem fez e a hora. Essa é a F2. Ao terminar, volte para o slide 17 (arquitetura) e siga normalmente.
