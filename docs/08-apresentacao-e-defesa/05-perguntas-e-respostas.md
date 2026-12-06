# Perguntas e respostas para a arguição

Duas listas: as perguntas mais prováveis sobre o projeto inteiro (parte A) e as 12 perguntas do "Banco de perguntas para arguição" do Caderno de Dinâmicas (parte B). Cada resposta diz quem responde primeiro e onde está a evidência no repositório. Como a arguição é individual, todos devem conseguir dar pelo menos a resposta curta de qualquer pergunta.

**Se ninguém souber:** "Não sei responder com segurança agora; posso conferir e trazer depois." Nunca inventar um número ou uma regra.

## Parte A · Perguntas sobre o projeto

### A1. Por que esse tema?

**Quem responde:** Felipe.

Os três pontos (saldo, prazo e pendências) aparecem no uso real de contratos públicos, têm base na Lei 14.133 e cabiam em seis dias sem mexer na esteira.

**Evidência:** [A01, justificativa](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md); base legal no [processo em BPMN](../02-processo-e-requisitos/01-processo-bpmn.md) (Lei 14.133/2021, arts. 124, 125 e 162).

### A2. Qual a diferença entre OS e OFB?

**Quem responde:** Felipe.

OS é a Ordem de Serviço; OFB, a Ordem de Fornecimento de Bens (IN SGD/ME 94/2022, art. 2º). O sistema trata as duas pela mesma esteira.

**Evidência:** [A02](../06-gerenciamento-do-projeto/A02-partes-interessadas.md); [referências](06-referencias.md).

### A3. Onde entra o que vimos em aula?

**Quem responde:** Felipe.

Cada slide usa uma aula do Ciclo 1: processos (BPMN), requisitos (histórias e casos de uso), projeto em camadas, teste e gerência de configuração.

**Evidência:** [Ficha 1](../09-fichas-do-caderno/ficha-01-jornada-do-ciclo-1.md), que liga cada unidade (U1 a U7) a uma evidência; slide 4.

### A4. O que ficou de fora, e por quê?

**Quem responde:** Gabriel.

Glosa com valor e cancelamento de OS ficaram para a 2.1; fiscais por contrato, anexos, PDF, e-mail e segregação de funções, para a 3.0. Foi a priorização MoSCoW dentro do prazo.

**Evidência:** [Ficha 7](../09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md); slide 11.

### A5. Como vocês sabem que a F1 funciona?

**Quem responde:** Matheus.

Cada regra tem testes com o código dela no nome, o pipeline roda todos a cada PR e o próprio roteiro da demonstração é um teste (`test_roteiro_demo`).

**Evidência:** testes `test_rn01_*`, `test_rn02_*` e `test_rn03_*` na [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md); [casos de teste](../05-qualidade-e-testes/02-casos-de-teste.md); [demonstração](04-demonstracao.md).

### A6. O sistema está pronto para produção?

**Quem responde:** Vitor.

Não, é didático. As limitações estão no README: senhas de demonstração na tela de login (D22), sem segregação de funções (D21) e SQLite, que não aguenta muitos usuários gravando ao mesmo tempo.

**Evidência:** [README](../../README.md), "Limitações conhecidas"; [roteiro de retomada, seção 8](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#8-riscos-conhecidos).

### A7. Outra equipe conseguiria continuar?

**Quem responde:** Vitor.

Sim: o README e o roteiro de retomada explicam como subir do zero, voltar uma versão e quem sabe o quê. Testamos em 04/12, num clone novo: subiu em 14 segundos. O teste foi feito com a ferramenta, não por outra equipe (M08); é a parte que gostaríamos de repetir com alguém de fora.

**Evidência:** [roteiro de retomada, seção 9](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#9-teste-de-retomada); [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M08.

### A8. Vocês usaram IA?

**Quem responde:** Vitor.

Sim, o Claude Code, como está no README. O grupo decidiu tema, regras e prioridades; a ferramenta executou as mudanças pela conta do Vitor, e cada PR só entrou com os testes verdes no pipeline.

**Evidência:** [README](../../README.md), "Uso de inteligência artificial"; [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M03, M05 e M06.

### A9. Quem fez o quê?

**Quem responde:** cada um, pela sua parte.

O código e os documentos foram feitos com o Claude Code, pela conta do Vitor (M03). Cada integrante responde por uma parte, a mesma que apresenta: o Felipe pela gestão do projeto (Kit A01 a A12, cronograma, riscos, burndown, lições e aceite); o Gabriel pelo processo, requisitos, UML, modelo de dados e rastreabilidade; o Matheus por F1, F2 e F3, pela arquitetura em camadas, pelos ADRs e pela demonstração; o Vitor pelo ambiente, testes, pipeline, issues, release e retomada.

**Evidência:** [divisão das falas](03-divisao-das-falas.md); [A06](../06-gerenciamento-do-projeto/A06-raci.md).

### A10. Qual foi a maior dificuldade?

**Quem responde:** Felipe.

O Git e o GitHub, sendo do segundo semestre. Simplificamos o fluxo (M02 e lição L2) e, depois de PRs juntados sem aprovação (lição L1), passamos a usar uma conta só, a do Vitor, com o pipeline verde como condição para o merge (M06).

**Evidência:** [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md), L1 e L2; [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M02 e M06.

### A11. O que fariam diferente?

**Quem responde:** Felipe.

Decidir desde o primeiro dia quem junta os PRs e em que ordem, e começar a demonstração e os slides mais cedo.

**Evidência:** [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md), ações das lições L1 e L5.

### A12. O BPMN mostra só o que mudou?

**Quem responde:** Gabriel.

Não. Ele mostra o processo inteiro de fiscalização, da emissão ao pagamento, em BPMN 2.0. Como são 12 passos, a gente dividiu em duas partes ligadas pelo evento de link "A". A parte 1 tem o antes (as-is) e o depois (to-be); em rosa está o que a 2.0 colocou: o gateway "Cabe no saldo e na vigência?" antes de emitir (F1) e o evento de tempo "Prazo vencido", preso na borda de "Entregar objeto", que abre o caminho de cobrar a contratada (F3). Ele é não interruptivo: a contratada ainda pode entregar. A parte 2 não mudou. A F2 não aparece porque é uma tela, não uma atividade do processo.

**Evidência:** [processo em BPMN](../02-processo-e-requisitos/01-processo-bpmn.md), com a legenda dos símbolos e a tabela que liga cada tarefa ao botão do sistema; slides 9 e 10. Notação: OMG (2011).

## Parte B · Banco de perguntas do Caderno

### B1. Qual requisito este teste protege?

**Quem responde:** Gabriel.

Cada teste leva no nome o código da regra ou do defeito que protege. Por exemplo, `test_rn01_valor_acima_do_saldo_e_bloqueado` protege a RN-01 (valor dentro do saldo), `test_d13_evidencia_com_espacos_nao_registra_a_etapa` protege a correção do D13, e `test_login_page` aponta o RF-02 (acesso autenticado). A matriz liga cada requisito ao código, aos testes e ao PR, e não há teste sem linha nela. Para rodar os testes de uma regra: `pytest -k rn01`.

**Evidência:** [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md); [Ficha 5](../09-fichas-do-caderno/ficha-05-leitura-orientada.md). **Autor:** Sommerville (2018), cap. 4, rastreabilidade de requisitos.

### B2. Qual decisão de arquitetura é a mais difícil de reverter, e por quê?

**Quem responde:** Matheus.

O ADR-001: manter Flask e SQLite num monólito em camadas. Trocar o banco ou o framework depois mexeria em modelos, rotas e testes. Por isso foi decidida no primeiro dia, olhando o prazo de seis dias e o volume de uma demonstração.

**Evidência:** [ADR-001](../07-sustentacao-e-encerramento/02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md). **Autor:** Sommerville (2018), cap. 6 (arquitetura como decisões de alto impacto) e cap. 9 (evoluir é mais barato que substituir).

### B3. Que evidência mostra que a aplicação está operável agora?

**Quem responde:** Vitor.

- `GET /health` responde `{"status": "ok", "banco": "ok", "versao": "2.0.0"}`, sem login.
- O pipeline da `main` está verde: 95 testes e 93% de cobertura, e entre eles o `test_roteiro_demo`, que executa a demonstração.
- O teste de retomada de 04/12: num clone novo, só com o README, o sistema subiu em 14 segundos, o `/health` respondeu ok, o roteiro da demonstração passou no navegador e os 95 testes passaram (feito pela ferramenta, não por outra equipe, M08).

**Evidência:** aba Actions do repositório; [roteiro de retomada, seções 5 e 9](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#9-teste-de-retomada); [Ficha 8](../09-fichas-do-caderno/ficha-08-prontidao-para-release.md).

### B4. O que acontece se a implantação falhar no meio do processo?

**Quem responde:** Vitor.

A publicação é manual, pelos passos do README, numa máquina local; não há implantação automática. Se falhar, volta-se para a tag anterior (`git checkout v2.0.0-rc1` ou `v1.0.0`), reinstala-se o `requirements.txt` e sobe-se de novo. A 2.0 não mudou o esquema do banco, então o mesmo `os_ofb.db` funciona nas duas versões. O backup é a cópia do `os_ofb.db` com o sistema parado; se o banco corromper, apaga-se o arquivo e roda-se o seed. Se o banco cair com o sistema no ar, o `/health` responde 503; quando acontece um erro 500, o erro completo aparece no log do terminal.

**Evidência:** [roteiro de retomada, seções 5 e 7](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#7-rollback-e-recuperação); [Ficha 8](../09-fichas-do-caderno/ficha-08-prontidao-para-release.md). **Autor:** Sommerville (2018), cap. 25, gerenciamento de configuração.

### B5. Qual mudança pode quebrar comportamento já entregue?

**Quem responde:** Matheus.

Nesta release, foi tirar as regras do `app.py` (risco R6, o risco técnico principal da Ficha 7). A defesa foram os testes de caracterização, escritos antes da mudança no PR #28, que passam no código antigo e no novo. Nas próximas versões, o que mais pode quebrar a esteira são mudanças em quem age em cada status, como a segregação de funções (D21) e a fila depois de "Pendência documental" (2.1). Qualquer diferença aparece em `test_matriz_papel_status_acao` e em `tests/test_caracterizacao.py`. Trocar o banco (ADR-001) também mexeria em modelos, rotas e testes.

**Evidência:** [ADR-002](../07-sustentacao-e-encerramento/02-adrs/ADR-002-regras-numa-camada-de-servico.md); [Ficha 7](../09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md); [A07](../06-gerenciamento-do-projeto/A07-riscos.md), R6. **Autor:** Feathers (2004), testes de caracterização.

### B6. Como outra equipe descobre as configurações necessárias?

**Quem responde:** Vitor.

Pelo `.env.example`, que é o modelo do arquivo `.env`, e pela tabela de variáveis do README e do roteiro de retomada: `SECRET_KEY` (com o comando para gerar uma chave), `DATABASE_URL` e `COOKIE_SECURE`. O `config.py` lê essas variáveis do `.env`, que nunca vai para o GitHub. A versão do Python está fixada no `.python-version`.

**Evidência:** [README](../../README.md), "Variáveis de ambiente"; [roteiro de retomada, seção 3](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#3-configurações).

### B7. Que débito técnico foi assumido conscientemente?

**Quem responde:** Vitor (e Matheus, para a arquitetura).

| Débito | Motivo registrado no repositório | Onde está registrado |
| --- | --- | --- |
| Sem segregação de funções (D21): o admin executa todos os passos | grande demais para seis dias (Ficha 7); a regra e o teste entram com o vínculo usuário–contrato, na 3.0 | README ("registrado como débito para a 3.0"); issue #21; matriz |
| Credenciais de demonstração e chave padrão (D22) | as senhas existem só para a demonstração em sala; correção prevista para a 2.1 | README; issue #22; Ficha 4 |
| D08 em parte: a contratada vê ordens de todos os contratos | o sistema não liga usuário a contrato; o vínculo fica para a 3.0 | A10, M04; issue #8 |
| SQLite | o volume atual não justifica um servidor de banco; banco gerenciado na 3.0 | ADR-001 |
| Saldo somado a cada abertura da lista de contratos | com o volume da demonstração, calcular custa milissegundos | ADR-003 |
| Regras da esteira: fila depois de "Pendência documental" e ordem em correção sem prazo próprio | ficam para a 2.1 | README |
| Rotas ainda leem os modelos direto para listar e gravar | o ADR-002 decidiu tirar das rotas só as regras (as decisões), e mover mais código aumentaria o risco de quebrar o que funcionava, o principal risco técnico do plano de 01/12 | [arquitetura](../03-projeto-do-sistema/01-arquitetura.md) |
| Log só no terminal, sem arquivo nem serviço central | o plano de 01/12 pedia "rota /health e log de erros" (item Should, das Fichas 4 e 8); o log de erros no terminal atende isso, e arquivo ou serviço central não estavam no escopo | Ficha 4 |
| Fuso fixo UTC−3 | o plano de 01/12 registra que o horário de Brasília é UTC−3, "sem horário de verão desde 2019"; se o horário de verão voltar, basta mudar `FUSO_BRASILIA` em `services.py` | roteiro de retomada, seção 8 |

**Evidência:** [README](../../README.md), "Limitações conhecidas"; [roteiro de retomada, seção 8](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#8-riscos-conhecidos); [Ficha 4](../09-fichas-do-caderno/ficha-04-clinica-de-sustentacao.md).

### B8. Qual autor e capítulo sustentam a escolha realizada?

**Quem responde:** cada um, pela sua parte.

| Escolha | Autor, obra e capítulo | Onde está |
| --- | --- | --- |
| Monólito em camadas | Sommerville (2018), cap. 6 e cap. 9 | ADR-001 |
| Regras numa camada sem Flask | Sommerville (2018), cap. 6; Pressman e Maxim (2021), conceitos de projeto | ADR-002 |
| Testes de caracterização antes de refatorar | Feathers (2004) | ADR-002, A12 (L4) |
| Saldo e atraso calculados | Dennis, Wixom e Roth (2014), normalização | ADR-003 |
| Rastreabilidade requisito → teste | Sommerville (2018), cap. 4 | matriz, Ficha 5 |
| Priorização MoSCoW | Sommerville (2018), cap. 4 | Ficha 7 |
| Abordagem híbrida | Sommerville (2018), seção 23.2 | gestão, A04 |
| Riscos com dono e indicador | Sommerville (2018), Fig. 22.3, 22.5 e 22.6 | A07 |
| Testes por nível e técnica | Sommerville (2018), cap. 8; Polo (2020) | plano de testes |
| Release e controle de versão | Sommerville (2018), cap. 25 | slide 20, Ficha 8 |
| Formato dos ADRs | Nygard (2011) | ADR-001 |

**Evidência:** [referências](06-referencias.md); [Ficha 5](../09-fichas-do-caderno/ficha-05-leitura-orientada.md); [ADRs](../07-sustentacao-e-encerramento/02-adrs/).

### B9. Que risco tem maior impacto na próxima iteração?

**Quem responde:** Vitor.

Para a próxima versão, o risco de sustentação mais crítico é a configuração insegura por padrão (D22): quem publicar o sistema sem criar o `.env` roda com uma chave secreta conhecida, e a tela de login mostra as senhas de demonstração. A menor ação é o sistema se recusar a subir sem `SECRET_KEY` fora do modo de demonstração e esconder as credenciais da tela de login (issue #22, para a 2.1). A prova serão dois testes automáticos. Nesta release, o risco de maior exposição foi o prazo (R1, exposição 9).

**Evidência:** [Ficha 4](../09-fichas-do-caderno/ficha-04-clinica-de-sustentacao.md); [A07](../06-gerenciamento-do-projeto/A07-riscos.md). **Autor:** Sommerville (2018), cap. 9 e cap. 25.

### B10. O que está explicitamente fora do escopo desta entrega?

**Quem responde:** Gabriel.

Glosa com valor e valor líquido a pagar, cancelamento de OS/OFB, fiscais designados por contrato, anexos de evidência, termos de recebimento em PDF, notificações por e-mail, segregação de funções (D21) e publicação na nuvem. Também ficou de fora o vínculo da contratada com os contratos dela (resto do D08, M04).

**Evidência:** [A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md), "Fora do escopo"; [Ficha 7](../09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md). **Autor:** Sommerville (2018), cap. 4, priorização de requisitos.

### B11. Como se comprova que a evolução não introduziu regressão?

**Quem responde:** Vitor (com o Matheus).

- Os testes de caracterização (`tests/test_caracterizacao.py`) registraram o comportamento da `v1.0.0` antes da refatoração e passam no código antigo (commit `337e77a`) e no novo (commit `31587ce`), no PR #28.
- Os 3 testes originais da `v1.0.0` continuam passando.
- O pipeline roda os 95 testes a cada push na `main` e a cada pull request, e nada entra na `main` sem o pipeline verde.
- Cada defeito de comportamento corrigido ganhou um teste que falhava antes e passa depois.
- O esquema do banco não mudou: o mesmo arquivo serve à `v1.0.0` e à `v2.0.0`.

**Evidência:** [ADR-002](../07-sustentacao-e-encerramento/02-adrs/ADR-002-regras-numa-camada-de-servico.md); [plano de testes](../05-qualidade-e-testes/01-plano-de-testes.md) (nível de regressão); [A12](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md), L4. **Autor:** Feathers (2004); Sommerville (2018), cap. 8.

### B12. Que documentação permite retomar o projeto sem apoio oral?

**Quem responde:** Vitor.

O [README](../../README.md) (instalação, variáveis, testes, roteiro da demonstração e limitações), o [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md) (subir do zero, configurações, banco, saúde, rollback, riscos e quem sabe o quê), o [CHANGELOG.md](../../CHANGELOG.md), os [ADRs](../07-sustentacao-e-encerramento/02-adrs/), o [guia de Git](../04-ambiente-implementacao-e-versionamento/05-guia-git-passo-a-passo.md) e os defeitos restantes como issues abertas. O teste de 04/12, feito pela ferramenta num clone novo, mostrou que o README basta para subir o sistema do zero; ele não prova que uma pessoa de fora entende o projeto sem ajuda, porque não foi feito por outra equipe (M08).

**Evidência:** [roteiro de retomada, seção 9](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#9-teste-de-retomada); [Ficha 4](../09-fichas-do-caderno/ficha-04-clinica-de-sustentacao.md). **Autor:** Sommerville (2018), cap. 9 e cap. 25.
