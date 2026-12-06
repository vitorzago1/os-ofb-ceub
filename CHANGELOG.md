# Changelog

Formato baseado no Keep a Changelog. As versões seguem o versionamento semântico (SemVer).

## [Não lançado]

Só documentação e testes. No código do sistema, mudaram apenas dois comentários de documentação (docstrings), em `services.py` e `dados_demo.py`, que apontavam para caminhos antigos; o comportamento é o da `2.0.0`.

### Alterado

- A pasta `docs/` foi reorganizada pelos oito critérios do Projeto Integrador, em pastas numeradas de `01-jornada-evidenciada` a `08-apresentacao-e-defesa`, mais `09-fichas-do-caderno` e `10-checklist-final.md` (PR #39). Cada documento ficou num arquivo próprio, e os textos foram revisados para uma linguagem mais simples. O `GUIA_GIT.md` foi para `docs/04-ambiente-implementacao-e-versionamento/`.
- Para onde foram os caminhos antigos, citados nas seções `2.0.0` e `2.0.0-rc1` abaixo e nas notas das releases no GitHub (em 05/12, as notas das duas releases ganharam um aviso com estes caminhos novos):
  - `docs/rastreabilidade.md` → `docs/01-jornada-evidenciada/02-matriz-de-rastreabilidade.md`
  - `docs/diagramas/processo-bpmn.md` → `docs/02-processo-e-requisitos/01-processo-bpmn.md`
  - `docs/diagramas/` (arquitetura, modelo de dados, UML e telas) → `docs/03-projeto-do-sistema/`
  - `GUIA_GIT.md` → `docs/04-ambiente-implementacao-e-versionamento/05-guia-git-passo-a-passo.md`
  - `docs/testes.md` → `docs/05-qualidade-e-testes/02-casos-de-teste.md`
  - `docs/gestao/` → `docs/06-gerenciamento-do-projeto/`
  - `docs/adr/` → `docs/07-sustentacao-e-encerramento/02-adrs/`
  - `docs/retomada.md` → `docs/07-sustentacao-e-encerramento/03-roteiro-de-retomada.md`
  - `docs/fichas/` → `docs/09-fichas-do-caderno/`
- No GitHub, em 05/12, à noite: os marcos It1, It2 e It3 foram fechados (a issue #8, do D08, continua aberta no It2, de propósito, M04); nas notas da `v2.0.0-rc1`, o pipeline passou a dizer "a cada push na `main` e a cada pull request", como no arquivo `testes.yml` da tag.
- Vídeo de reserva da demonstração fora do plano (A10, M09) (PR #38). A Ficha 10 deixou de dizer que o repositório é privado (PR #37).
- Pendências da documentação resolvidas a partir do plano de 01/12 e do histórico do GitHub: o motivo de D09, D10, D17, D19, D20 e D22 ficarem para a 2.1 (backlog) e dos três débitos aceitos (perguntas, B7); o critério "grupo coeso" do A01, que vira a arguição individual de 07/12; e a evidência do Gabriel e do Matheus na Ficha 9.
- Planilha do Kit com os caminhos novos da `docs/` e os cards dos PRs #37 a #40 no quadro Kanban.
- Referências: PMBOK (PMI, 2025), onde Vargas (2018) é usado (A01 e A03) e o capítulo de Dennis, Wixom e Roth no ADR-003. O slide de referências ganhou o PMBOK.
- Revisão final da documentação (05/12): números do Git, do pipeline e dos testes atualizados até o PR #42, com o resultado registrado antes separado da execução local de 05/12 (95 testes passaram, 93% de cobertura); ressalvas do merge do PR #29 e do horário das tags `v2.0.0-rc1` e `v2.0.0`; resposta literal do `/health`; e a exceção da soma em SQL do painel e dos Relatórios registrada no ADR-003. Também nesta revisão: o processo foi redesenhado em BPMN 2.0 (pool, raias, gateways com X, evento de tempo de borda não interruptivo e eventos de link), em duas partes, com o as-is e o to-be e uma tabela que liga cada tarefa ao botão do sistema; o diagrama de classes, os casos de uso e o diagrama de sequência foram conferidos com o código; a matriz de rastreabilidade, o backlog e a Ficha 7 passaram a dizer o que o D08 cobre em parte; no gerenciamento, o caminho crítico do A04, a tabela do A09 no formato do Kit (com IDC e custo real como "não medido"), a situação dos riscos no A07 e as mudanças M01 e M04 no A10 foram corrigidos; e os slides foram refeitos (27 páginas: 24 para falar e 3 de apoio).

### Adicionado

- Testes do ensaio, em 05/12, feitos pela ferramenta de IA no Mac do Vitor: a suíte completa (95 testes, 93% de cobertura) e os cinco passos da demonstração no navegador, todos com o resultado esperado (`docs/05-qualidade-e-testes/03-testes-automatizados-e-resultados.md`).
- Mudanças M10 e M11 no A10: sem contato com o professor antes da defesa, os quatro apresentam juntos em 07/12, com um plano para o caso de o professor pedir para seguir o sorteio de 10/11; o ensaio passa a ser individual, e o envio no AVA passa para a conta do Vitor. Riscos R7 e R8, cronograma, comunicação, burndown, pendências, linha do tempo e Fichas 2, 9 e 10 atualizados.
- Mapa de requisitos, histórias de usuário, backlog MoSCoW, modelo de desenvolvimento, linha do tempo, tecnologias, estrutura do código, organização do Git, resultados dos testes, cobertura, pipeline, registro de defeitos, quadro Kanban, documentação da release, roteiro da apresentação e Fichas 3 e 6 em arquivos próprios.
- `docs/README.md`, com o índice das pastas, e `docs/10-checklist-final.md`, com o que está concluído, parcial ou pendente.
- `docs/08-apresentacao-e-defesa/01-slides.pdf`: os slides em PDF, sem as notas de fala (27 páginas na revisão de 05/12).
- `docs/02-processo-e-requisitos/bpmn/`: as figuras do BPMN em SVG (as-is e to-be da parte 1, e a parte 2) e o script `gerar_bpmn.py`, que as gera.

### Corrigido

- O teste `test_rn02_prazo_igual_ao_fim_passa_e_o_dia_seguinte_bloqueia` usava como prazo 15/01/2027, e não o dia seguinte ao fim do contrato (01/01/2027). Agora confere a fronteira que o nome diz.
- Vários textos diziam que o pipeline roda "a cada push". Ele roda a cada push na `main` e a cada pull request, como está no `testes.yml` desde o PR #23.
- O README dizia que todos os commits estão na conta do Vitor. Os commits de merge dos PRs #23, #30, #31, #32 e #34 saíram das contas do Matheus e do Gabriel. O merge do PR #33 também saiu da conta do Gabriel, mas ficou fora do caminho que chega à `main`.
- Referência completa de Humble e Farley (2010), que a Ficha 8 já citava.
- As issues #11, #12, #14, #15, #16, #18, #26 e #27, resolvidas na `2.0.0`, tinham ficado abertas porque os PRs delas entraram em branches da pilha. Foram fechadas à mão no GitHub, e os documentos passaram a mostrar isso.
- O README e o registro de defeitos passam a dizer que o D22 fica para a 2.1, como o backlog e o CHANGELOG. A Ficha 8 deixou de chamar a publicação na nuvem de item Could: ela está fora do escopo no A01 e na Ficha 7.

## [2.0.0] - 2026-12-04

Versão final da Release 2.0 "Saldo, prazos e pendências". Tem o mesmo código da `2.0.0-rc1`; muda só a documentação.

### Alterado

- Registro do teste de retomada em `docs/retomada.md`, seção 9: o sistema subiu do zero em 14 segundos, seguindo só o README. O teste foi feito pela ferramenta de IA, num clone novo, e não por um colega de outra equipe (A10, M08) (PR #36).
- O README avisa para esperar `Running on` antes de abrir `127.0.0.1:5000` no macOS, achado do teste de retomada (PR #36).
- Kit, burndown e fichas com a situação depois da retomada (PR #36).

## [2.0.0-rc1] - 2026-12-04

Release 2.0 "Saldo, prazos e pendências", candidata a versão final. Vira a `2.0.0` depois do teste de retomada.

### Adicionado

- **F1 · Saldo e vigência (RN-01, RN-02, RN-03):** a emissão de OS/OFB é bloqueada acima do saldo do contrato ou com prazo fora da vigência, e a edição do contrato não deixa o valor ficar abaixo do comprometido. A lista de contratos mostra Comprometido e Saldo, e o formulário de emissão mostra o saldo de cada contrato (PR #29).
- **F2 · Minhas pendências (RN-04):** tela `/pendencias` com as ordens que esperam uma ação do papel, ordenadas pela urgência, e o total no menu. Para o admin, "Todas em aberto" (PR #30).
- **F3 · Alerta de atraso (RN-05):** selo "Atrasada há N dias", contador no painel e filtro "Só atrasadas" (PR #31).
- Dados de demonstração relativos à data de hoje, criados pelo comando `flask --app app seed` (`dados_demo.py`), e o teste `test_roteiro_demo`, que executa o roteiro da apresentação (PR #31).
- Rota `/health`, que confere o sistema e o banco e mostra a versão (PR #32).
- Testes de caracterização da esteira, escritos antes da refatoração (PR #28). Total de 95 testes, com cobertura de 93%.
- Documentação: roteiro de retomada, ADR-001 a ADR-003, diagramas, matriz de rastreabilidade, planilha de testes e fichas do Caderno.
- Plano de gestão em `docs/gestao`: Kit A01 a A12 preenchido (planilha e texto), burndown do A09 e lições L1 a L5; fichas 1, 2, 9 e 10 (PR #34, na `main` pelo PR #35).
- `GUIA_GIT.md` com o fluxo de trabalho do grupo (PR #24).
- Pipeline de testes no GitHub Actions (`.github/workflows/testes.yml`), a cada push na `main` e a cada pull request (PR #23).
- `.python-version`, `.gitignore`, `.env.example`, `requirements-dev.txt` e `pyproject.toml` (PR #23).

### Alterado

- Regras de negócio separadas das rotas: `workflow.py` (esteira) e `services.py` (saldo, vigência, atraso), sem mudar o comportamento da esteira (PR #28, ADR-002).
- Status, papéis e ações aparecem por extenso nas telas, e o filtro de status segue a ordem da esteira (PR #32).
- O pipeline roda só a instalação, os testes e a cobertura; o ruff continua disponível para uso local (PR #24).
- Modelo de pull request reduzido a três linhas (PR #24).
- O grupo passou a usar só a conta do GitHub do Vitor: o merge na `main` acontece com o pipeline verde, sem a aprovação de outro integrante (A10, M06). `GUIA_GIT.md` e modelo de pull request atualizados (PR #35).
- Código formatado com o ruff, sem mudar comportamento (PR #23).
- `requirements.txt` com todas as versões fixadas, inclusive as indiretas, e sem as ferramentas de teste; SQLAlchemy na linha 2.0, a suportada pelo Flask-SQLAlchemy 3.1 (PR #23).
- `config.py` lê o arquivo `.env` com o python-dotenv (PR #23).

### Corrigido

- D01: o projeto passa a exigir Python 3.12, que tem `scrypt` (PR #23).
- D02: o seed virou o comando `flask --app app seed` e não roda mais na importação do `app.py`; os testes usam banco em memória, recriado a cada teste (PR #23).
- D03: emissão acima do contrato, com prazo no passado ou em contrato vencido (F1, PR #29).
- D04: valor com Infinity, NaN, mais de 2 casas ou zero; agora só números finitos com 2 casas, a partir de R$ 0,01 (PR #29).
- D05: edição de contrato com fim antes do início e espaços no número (PR #29).
- D06: número repetido de contrato ou de OS/OFB dava erro 500; agora mostra aviso (PR #29).
- D07: ambiente reproduzível, com versões fixadas, `.python-version` e `.gitignore` (PR #23).
- D08 (parcial): a contratada não acessa mais Contratos, Relatórios nem o CSV (PR #30).
- D11: trilha e auditoria mostram a hora de Brasília, não a de UTC (PR #32).
- D12: valores em reais no padrão brasileiro em todas as telas e CSV com ponto e vírgula, que abre em colunas no Excel (PRs #31 e #32).
- D13: evidência feita só de espaços não registra a etapa (PR #29).
- D14: formulário expirado e erro 500 usam a tela de erro do sistema (PR #32).
- D15: roteiro de demonstração do README com todos os passos da esteira (PR #33).
- D16: no CSV, texto que começa com `=`, `+`, `-` ou `@` não vira fórmula (PR #32).
- D18: ordem sem prazo não derruba mais a lista nem a tela da ordem (PR #31).

### Em aberto

- D09, D10, D17, D19, D20 e D22 (2.1); D21 e o restante do D08, o vínculo da contratada com os contratos dela (3.0). Ver "Limitações conhecidas" no README.

## [1.0.0] - 2026-12-01

- Código-base OS_OFB_CEUB entregue pelo professor, usado como linha de base.
