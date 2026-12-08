# Quadro Kanban

O quadro mostra em que coluna está cada parte da Release 2.0 depois da defesa de 07/12. Ele é a aba Kanban da [planilha do Kit](Kit_Artefatos_OS_OFB_2.0.xlsx), no modelo "Quadro Kanban em planilha (Plano B)" que o próprio Kit oferece, passado para texto aqui.

As colunas são A fazer, Fazendo, Em revisão e Feito. Em revisão quer dizer PR aberto com o pipeline verde, esperando o merge. Feito quer dizer que entrou na main por um PR com o pipeline verde. O limite é de 2 itens em Fazendo e 2 em Em revisão, contando a coluna inteira, como no modelo do Kit. No plano a gente tinha combinado 2 por pessoa, mas o limite do Kit é mais rígido e o quadro cumpre os dois.

| Coluna | Card | Evidência |
| --- | --- | --- |
| Fazendo | Envio no AVA, cada um pela própria conta (até 07/12) | Este pacote |
| Feito | Repositório, 22 issues e pipeline | Tag v1.0.0, issues #1 a #22 e PRs #23 e #24 |
| Feito | Histórias F1, F2 e F3 | Issues #25 a #27 |
| Feito | Camadas, F1, F2, F3 e defeitos | PRs #28 a #32 |
| Feito | Teste de retomada e release v2.0.0 | PR #36 e tags v2.0.0-rc1 e v2.0.0 |
| Feito | Documentação, slides e revisões | PRs #33 a #35 e #37 a #43 |
| Feito | Versão simples dos textos, da planilha e dos slides | PR #44 |
| Feito | Revisão do grupo de 06/12: textos, slides e prints da instalação | PR #45 |
| Feito | Ajustes da análise do Gabriel: caminho crítico, slide 3 e Documento 08 | PR #46 |
| Feito | Revisão de autoria e Word do Gabriel | PR #47 |
| Feito | Texto neutro sobre IA e revisão do pacote pelo Felipe | PRs #48 e #49 |
| Feito | Plano B fora da demonstração | Commit 8fda97c e PR #50 |
| Feito | Ensaio e defesa com os quatro (07/12) | Aceite do professor na defesa |

Depois da defesa de 07/12, ficou um item em Fazendo, o envio no AVA, e zero em Em revisão. O limite de dois cartões por coluna foi respeitado. O ensaio e a defesa foram para Feito. O card do envio no AVA fica em Fazendo até cada um enviar o próprio pacote.

Uma ressalva: é uma foto guardada na planilha, e não um quadro vivo. A aba foi preenchida de uma vez em 04/12 a partir do histórico do GitHub. As atualizações vieram depois, junto com outros PRs de documentação. O andamento de cada dia está no [burndown](A09-status-e-burndown.md) e nas datas dos PRs, das issues e das tags no GitHub.

O mesmo quadro também está no GitHub Projects, ligado às issues e aos PRs do repositório: [OS/OFB 2.0 · Quadro Kanban](https://github.com/users/Felipemourafranzo/projects/1). Ele foi montado em 06/12 a partir do histórico do GitHub e tem uma coluna a mais, Próximas versões, com as 8 issues que ficaram em aberto de propósito para a 2.1 e a 3.0, como está no CHANGELOG. Esse quadro fica fora do git, na conta do Felipe, porque o GitHub só deixa ligar à aba Projects um quadro do mesmo dono do repositório.

Uma coisa não bateu de primeira entre o quadro e o GitHub. Os PRs #30 a #32 foram juntados nas branches da pilha, e não na main, então o GitHub não fechou sozinho as issues que eles corrigiam (#11, #12, #14, #15, #16, #18, #26 e #27). Elas foram fechadas à mão em 04/12, à noite. A issue #8 continua aberta de propósito, porque o defeito do acesso da contratada ficou só em parte.
