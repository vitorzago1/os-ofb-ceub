# Perguntas e respostas

As perguntas mais prováveis na arguição, a maioria tirada do banco de perguntas do Caderno. Se não souber, o combinado é dizer: "Não sei responder com segurança agora; posso conferir e trazer depois." Nunca inventar número nem regra.

**Por que esse tema?**
Saldo, prazo e pendências são problemas reais de contrato público, têm base na Lei 14.133 e cabiam em seis dias sem mexer na esteira de fiscalização.

**Qual a diferença entre OS e OFB?**
OS é Ordem de Serviço e OFB é Ordem de Fornecimento de Bens (IN SGD/ME 94/2022, art. 2º). O sistema trata as duas pela mesma esteira.

**Vocês usaram IA?**
Sim. A gente usou IA (Claude, pela conta do Vitor no GitHub) para ajudar a escrever o código, os testes e os textos. O tema, as regras e as prioridades foram decisão do grupo, e isso está escrito no README.

**Quem fez o quê?**
O código e os documentos foram feitos com a IA, pela conta do Vitor. Cada um responde pela frente que apresenta: Felipe pela gestão, Gabriel pelo processo e requisitos, Matheus pelas funcionalidades e pela arquitetura, Vitor pelos testes e pela release.

**Por que abordagem híbrida, e não sprints?**
A data e os marcos eram fixos e sprint não cabe em seis dias, então o que era fixo foi planejado e o dia a dia era pra ficar num quadro Kanban (SOMMERVILLE, 2018, seção 23.2). Sendo sincero: na prática a gente acompanhou mais pelas issues e pelos PRs no GitHub, e o quadro foi preenchido depois.

**O que ficou de fora do escopo?**
Glosa com valor, cancelamento de OS/OFB, fiscais por contrato, anexos, termos em PDF, e-mail, segregação de funções e publicação na nuvem. Ficou fora pelo MoSCoW, para caber no prazo.

**Qual requisito este teste protege?**
Quase todo teste leva no nome o código da regra ou do defeito, como `test_rn01_valor_acima_do_saldo_e_bloqueado`, que protege a regra do saldo. A matriz de rastreabilidade liga cada regra ao código, aos testes e ao PR (SOMMERVILLE, 2018, cap. 4).

**Qual decisão de arquitetura é a mais difícil de reverter?**
Manter Flask e SQLite num monólito (ADR-001), porque trocar o banco ou o framework depois mexeria em modelos, rotas e testes (SOMMERVILLE, 2018, cap. 6).

**Que evidência mostra que a aplicação está funcionando agora?**
A rota `/health` responde ok com a versão 2.0.0, o pipeline da main está verde e o teste que roda o roteiro da demonstração passa. No teste de retomada de 04/12, feito pela IA num clone novo, o sistema subiu em 14 segundos.

**E se a implantação falhar no meio?**
A publicação é manual, pelo README. Se der errado, volta-se para a tag anterior (`v2.0.0-rc1` ou `v1.0.0`), e o mesmo banco funciona nas duas, porque a 2.0 não mudou as tabelas.

**Que mudança pode quebrar o que já funcionava?**
Nesta versão foi tirar as regras do `app.py`. Para isso não acontecer, os testes de caracterização foram escritos antes e passaram no código antigo e no novo (FEATHERS, 2004).

**Como vocês provam que não houve regressão?**
Os testes de caracterização, os 3 testes originais que continuam passando e o pipeline, que roda a suíte inteira em todo PR antes de entrar na main.

**Como outra equipe descobre as configurações?**
Pelo `.env.example`, que é o modelo do `.env` (o README manda copiar um para o outro). A versão do Python está fixada no `.python-version`.

**Que débito técnico vocês assumiram de propósito?**
Sem segregação de funções (o admin faz tudo), senhas de demonstração na tela de login, contratada sem vínculo com o contrato e o SQLite. Cada um está no README e nas issues, com a versão em que deve entrar.

**Que risco pesa mais na próxima versão?**
A configuração insegura por padrão: quem publicar sem `.env` usa uma chave conhecida. A ação é o sistema não subir sem `SECRET_KEY` fora da demonstração, prevista para a 2.1.

**Que documentação permite retomar o projeto sem ajuda?**
O README, o roteiro de retomada, o CHANGELOG e os ADRs. O teste de retomada foi feito pela IA, e não por outra equipe, então ele mostra que o README basta para subir o sistema, mas não que alguém de fora entende tudo sozinho.

**Qual foi a maior dificuldade?**
O Git. Teve merge sem aprovação no PR 0 e em cinco PRs do dia 4, e a gente passou a juntar tudo por uma conta só, com o pipeline verde.

**O sistema está pronto para produção?**
Não, é didático. As limitações estão no README: senhas de demonstração, sem segregação de funções e SQLite.
