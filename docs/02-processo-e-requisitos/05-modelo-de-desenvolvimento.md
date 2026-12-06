# Modelo de desenvolvimento

A gente usou um modelo incremental e híbrido: plano para o que não podia mudar, e Kanban com iterações curtas para o dia a dia.

A data não podia mudar: a apresentação é em 07/12, e o envio no AVA fecha no mesmo dia. Para o trabalho, eram seis dias (01 a 06/12). Por isso o grupo separou o projeto em duas partes:

- Plano para o que é fixo: Termo de Abertura, EAP, cronograma com caminho crítico, estimativas com reserva e três marcos, It1 Planejamento (02/12), It2 Construção (04/12) e It3 Entrega (05/12).
- O plano era usar um quadro Kanban, com até dois itens em andamento por pessoa e uma reunião curta por dia. No dia a dia, a gente acompanhou mais pelas issues, pelos PRs e pelo status do A09. Em 04/12, o Claude montou o quadro de uma vez, a partir do histórico do GitHub, e atualizou depois. As reuniões ficaram sem registro.

A gente juntou duas ideias da U2. De um lado, planejou o que era fixo. Do outro, ajustou as tarefas no dia a dia. Essa combinação é a abordagem híbrida que Sommerville explica em Engenharia de software (2018, seção 23.2 e caps. 2 e 3).

O desenvolvimento foi incremental: cada história virou um PR (F1 no #29, F2 no #30 e F3 no #31), e nada entra na `main` sem o pipeline verde. Isso segue a ideia de testar antes de juntar e nunca quebrar a construção do sistema (SOMMERVILLE, 2018, seção 24.4). Sprints não foram usadas, porque não cabem em seis dias.

Uma tarefa está pronta quando o código entrou na `main` por um PR com o pipeline verde, os testes da mudança passam e a documentação foi atualizada no mesmo PR.

O processo mudou durante o projeto (Git mais simples, o Claude fazendo as mudanças por etapas, PRs pela conta do Vitor, ensaio individual), mas a data da defesa não mudou. Cada mudança está no [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md).
