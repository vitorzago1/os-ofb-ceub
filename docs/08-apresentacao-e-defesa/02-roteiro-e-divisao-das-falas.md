# Roteiro e divisão das falas

## Quem fala o quê

| Quem | Slides | Tempo |
| --- | --- | --- |
| Felipe | 1 a 5 | 5 min 10 s |
| Gabriel | 6 a 9 | 3 min 30 s |
| Matheus | 10 a 12 (demonstração no 11) | 4 min, sendo uns 2 min de demonstração |
| Vitor | 13 e 14 | 2 min 30 s |
| Felipe | 15 | 1 min |

Juntando as falas, dá perto de 16 minutos. Isso cabe nos 15 a 20 minutos da rubrica. Depois, o professor faz as perguntas individuais.

Cada um começa pela parte que acompanhou no A06. Como o professor pode perguntar sobre qualquer parte para qualquer integrante, cada pessoa também estuda com seu par: Felipe com Gabriel, e Matheus com Vitor. O ensaio da própria fala é individual.

O plano é apresentar os quatro juntos em 07/12. No sorteio de 10/11, só o Vitor ficou em 07/12, e Felipe, Gabriel e Matheus ficaram em 14/12. Se o professor pedir para seguir o sorteio, cada um apresenta a própria parte na sua data, e a demonstração fica com o Matheus.

## As falas

A divisão segue as notas do PowerPoint. As falas abaixo servem de guia para a apresentação.

### Slide 1 · OS/OFB 2.0 · Felipe (uns 30 s)

Olá, professor. A gente é o Felipe, o Gabriel, o Matheus e o Vitor. Nosso trabalho é uma evolução do OS/OFB, o sistema que a gente usou em sala. Na versão 2.0, que a gente chamou de "Saldo, prazos e pendências", implementamos três melhorias: o bloqueio da emissão por saldo e vigência, a tela Minhas pendências e o alerta de atraso. Fizemos isso tirando as regras de negócio das rotas e colocando numa camada própria, com testes automáticos que rodam no GitHub a cada mudança.

Eu começo com o problema e com a organização do grupo. Depois o Gabriel fala do processo e dos requisitos, o Matheus mostra o sistema funcionando e o Vitor fala dos testes e do GitHub. No final eu volto pra fechar.

### Slide 2 · O que faltava no OS/OFB · Felipe (uns 60 s)

O OS/OFB é o sistema que a gente usou em sala. Ele controla as ordens de serviço e de fornecimento de bens dos contratos de TI de um órgão público. Cada ordem passa por várias etapas e por vários fiscais até ser paga.

Quando a gente estudou o sistema, achou três problemas:

1. Dava pra emitir uma ordem maior que o saldo do contrato, ou num contrato que já tinha vencido.

2. Quando o prazo de entrega passava, nenhuma tela avisava.

3. Cada fiscal tinha que procurar as ordens dele no meio de todas.

A versão 2.0 resolve esses três pontos.

Se perguntarem: OS é ordem de serviço e OFB é ordem de fornecimento de bens.

### Slide 3 · A versão 2.0: três melhorias · Felipe (uns 60 s)

Pra cada problema, uma melhoria.

A primeira é o saldo e a vigência: o sistema não deixa emitir a ordem se ela passar do saldo ou do prazo do contrato.

A segunda é a tela Minhas pendências. A lista mostra as ordens que esperam uma ação do papel de quem entrou, como o fiscal técnico ou a contratada.

A terceira é o alerta de atraso. A lista e o painel mostram as ordens que já passaram do prazo e ainda estão com o status de emitida.

A gente escolheu poucas coisas de propósito, porque o prazo era curto. Essa versão está no GitHub como v2.0.0.

### Slide 4 · Como a gente se organizou · Felipe (uns 80 s)

A gente usou uma abordagem híbrida. As datas não podiam mudar, então elas foram planejadas antes. O dia a dia era pra sair de um quadro Kanban. Na prática, a gente acompanhou mais pelas issues e pelos pull requests no GitHub: cada tarefa virou um PR. Sprint não fazia sentido em uma semana. Essa ideia de juntar plano e ágil está no Sommerville.

Na divisão, eu acompanhei a gestão: o Kit de artefatos, o cronograma e os riscos. O Gabriel ficou com o processo, os requisitos e os diagramas. O Matheus acompanhou as três melhorias e a demonstração. E o Vitor ficou com os testes, o GitHub e a entrega.

Sobre o uso de IA: utilizamos o Claude como ferramenta de apoio no código, nos testes e nos textos. As mudanças feitas com esse apoio passaram pela conta do Vitor no GitHub. O tema, as regras e as prioridades foram definidos pelo grupo.

### Slide 5 · Cronograma e riscos · Felipe (uns 80 s)

O cronograma foi curto. No dia 1º a gente escolheu o tema e montou o repositório com a versão 1.0. Nos dias 2 e 3 veio o planejamento e o pipeline de testes no GitHub. No dia 4 entraram as três melhorias e a versão 2.0.0. No dia 5, documentos, slides e revisão. E hoje é a apresentação.

Dos riscos, esses três eram os que mais preocupavam. O prazo curto: a regra era cortar escopo, nunca a data. A demonstração falhar: se o sistema não abrir, a gente mostra pelas telas do slide 10. E as máquinas diferentes: no Mac do Vitor o sistema nem subia, por causa da versão do Python. A gente fixou o Python 3.12, e o pipeline testa tudo do zero a cada PR.

Os outros riscos e o cronograma completo estão no Kit de artefatos. Agora passo pro Gabriel.

### Slide 6 · O processo de fiscalização, em BPMN · Gabriel (uns 60 s)

Esse é o processo de fiscalização de uma ordem, desenhado em BPMN. Cada raia é um papel: o gestor do contrato, a contratada, o fiscal técnico e o fiscal administrativo.

O que está em laranja é o que mudou na versão 2.0. Lá em cima, antes de emitir, agora tem a pergunta "cabe no saldo e na vigência?". Se não cabe, o gestor ajusta a ordem. E na entrega, se o prazo vence, o gestor fica sabendo e cobra a contratada.

A tela Minhas pendências não aparece aqui porque ela é uma tela, não uma atividade do processo.

Essa é a primeira parte. A segunda, do recebimento definitivo até o pagamento, não mudou e está no repositório, junto com o desenho de antes.

### Slide 7 · Histórias de usuário e prioridades · Gabriel (uns 60 s)

Cada melhoria virou uma história de usuário, no formato "como, quero, para", com critérios de aceitação em Dado, Quando, Então. Aqui está a do saldo. O legal do critério é que ele já diz o teste: com R$ 200 mil emitidos num contrato de R$ 250 mil, uma ordem de R$ 50.000,01 não pode ser gravada.

Pra priorizar, a gente usou MoSCoW. As três melhorias e os defeitos mais graves eram Must. Ajustes de tela eram Should. Glosa e cancelamento ficaram como Could, pra uma 2.1. E anexos, PDF, e-mail e a separação de funções ficaram pra uma 3.0.

As três histórias estão como issues no GitHub, a 25, a 26 e a 27.

### Slide 8 · Casos de uso · Gabriel (uns 45 s)

No diagrama de casos de uso, os bonecos são os papéis do sistema. Os três casos em laranja são os novos, um pra cada melhoria. "Validar saldo e vigência" está ligado com include em "Emitir OS/OFB", porque toda emissão passa por ele. "Consultar pendências" serve pra todos os papéis. E "Acompanhar ordens atrasadas" é do gestor e do administrador. Os outros cinco casos já existiam na versão 1.0.

O desenho aqui é resumido; o completo, com as classes, a sequência e os estados, está no repositório.

### Slide 9 · Modelo de dados: nenhuma tabela nova · Gabriel (uns 45 s)

O banco tem cinco tabelas, as mesmas da versão 1.0. Um contrato tem várias ordens, e cada ordem tem vários registros na trilha.

A gente não criou tabela nem coluna. O saldo, o atraso e as pendências são calculados na hora, a partir do que já está gravado. Se o saldo ficasse guardado, ele podia ficar errado quando alguém esquecesse de atualizar. Calcular na hora evita deixar um saldo armazenado desatualizado. Essa decisão está registrada num ADR, o 003.

Agora o Matheus mostra o sistema.

### Slide 10 · As telas novas · Matheus (uns 40 s)

Antes da demonstração, essas são as três telas novas. Na primeira, a emissão acima do saldo é recusada e o sistema explica o motivo. Na segunda, a tela Minhas pendências, cada papel vê o que está esperando por ele, e o menu mostra o total. Na terceira, a ordem ainda emitida que passou do prazo ganha o aviso "Atrasada há tantos dias".

Uma coisa que a gente admite: essas telas são capturas do sistema pronto, e não um protótipo feito antes do código.

Agora vou mostrar isso funcionando.

Plano B: se o sistema não abrir na hora, eu explico o roteiro da demonstração por essas três telas.

### Slide 11 · Demonstração ao vivo · Matheus (uns 2 min, ao vivo)

Antes de apresentar, siga o README em uma cópia limpa do projeto e suba o sistema com os dados de demonstração. Abra uma janela normal com o gestor e uma anônima com o fiscaltec.

1. Como gestor, abro Contratos. O CT-002/2026 tem R$ 95 mil comprometidos e sobram R$ 5 mil de saldo.

2. Tento emitir uma OS de R$ 6 mil nesse contrato. O sistema bloqueia e diz que o valor excede o saldo. Nada é gravado.

3. Tento uma OS de R$ 1 mil com prazo depois do fim do contrato. Também é bloqueada, agora pela vigência.

4. No painel, o cartão Atrasadas mostra 1. Clico e aparece a OS-2026-001, atrasada há 3 dias.

5. Na outra janela, como fiscal técnico, abro Minhas pendências. Registro "Avaliação conforme" na OS-2026-002, com a evidência "Rede testada em todas as salas do bloco B.". A ordem sai da minha lista e o contador cai de 2 pra 1.

Se algo falhar: "vou mostrar pelas telas do slide anterior" e voltar um slide.

### Slide 12 · Arquitetura em três camadas · Matheus (uns 80 s)

Por dentro, o sistema continua sendo um Flask com banco SQLite, dividido em três camadas. Em cima, a apresentação: as rotas, as telas e os formulários. Embaixo, os dados: as tabelas e o banco.

A novidade da 2.0 é a camada do meio. As regras de negócio saíram do app.py e foram pra dois arquivos que não dependem do Flask: o workflow.py, que diz quem pode agir em cada etapa, e o services.py, com saldo, vigência e atraso. Assim a regra fica num lugar só e dá pra testar sem abrir o navegador. Esse código foi escrito pelo Claude, seguindo as regras que o grupo definiu. Pra preservar o que já funcionava, os testes de caracterização vieram antes da mudança, no PR 28.

Essas decisões estão registradas em três ADRs: manter Flask e SQLite, criar a camada de regras e calcular o saldo na hora. A base é o capítulo 6 do Sommerville, sobre arquitetura em camadas.

Agora passo pro Vitor.

### Slide 13 · Testes e pipeline · Vitor (uns 75 s)

Os testes foram escritos e rodados pelo Claude, pela minha conta. O grupo definiu o que conferir. Um exemplo é se o sistema bloqueia a emissão quando a ordem passa do saldo.

O mais importante é o pipeline. A cada pull request, o GitHub Actions instala o sistema do zero e roda todos os testes sozinho. Se ficar verde, pode juntar na main. Se ficar vermelho, tem que corrigir antes.

Os defeitos que apareceram no sistema antigo viraram issues no GitHub, da 1 até a 22. Um deles eu achei no Ciclo 1, rodando o sistema no meu Mac: ele não subia por causa do scrypt, que falta no Python 3.9 do Mac. Esse virou a issue 1.

Se perguntarem quantos testes: são 95, com 93% de cobertura, e isso está no documento de testes.

### Slide 14 · Git, pull requests e a versão 2.0.0 · Vitor (uns 75 s)

Todo o trabalho passou pelo GitHub. O caminho é sempre o mesmo: cria uma branch, faz os commits, abre um pull request, o GitHub roda os testes e, com tudo verde, junta na main. No começo, outro integrante aprovava o PR antes. Depois de dois merges sem revisão, a gente decidiu juntar só pela minha conta e só com o pipeline verde.

Pra marcar as versões a gente usou tags. A v1.0.0 é o sistema como a gente recebeu, no dia 1º. A v2.0.0-rc1 foi a versão de teste, e a v2.0.0 é a versão entregue, as duas no dia 4. A rc1 virou a final depois do teste de retomada, que rodou com o Claude em um clone novo, seguindo só o README. O teste com outra equipe ficou pendente. A release tem notas de versão e um CHANGELOG. Isso é o gerenciamento de configuração do Sommerville, capítulo 25.

O README explica como instalar e rodar o sistema, e tem um roteiro pra alguém de fora retomar o projeto. Tudo está no repositório. Agora o Felipe fecha.

### Slide 15 · O que a gente aprendeu · Felipe (uns 60 s)

Pra fechar, três coisas que a gente aprendeu.

Primeiro: ter os testes antes de mexer no código deu segurança. Quando as regras saíram do app.py, os testes mostraram que nada quebrou.

Segundo: revisar antes de clicar em Merge. Duas vezes um PR foi juntado antes da revisão. Não quebrou nada, mas a revisão ficou depois do merge, e isso virou lição.

Terceiro: desenhar os diagramas antes de programar. A gente fez depois, e eles serviram mais pra documentar do que pra guiar.

É isso. A gente pede o seu aceite da versão 2.0. Obrigado, professor, e estamos abertos a perguntas.
