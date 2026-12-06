# Backlog priorizado com MoSCoW

O backlog da Release 2.0 junta as três histórias (F1, F2 e F3) e os 22 defeitos encontrados no código-base (D01 a D22). A prioridade segue o MoSCoW da Unidade 3, como na [Ficha 7](../09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md):

- **Must (M):** obrigatório.
- **Should (S):** importante.
- **Could (C):** desejável.
- **Won't (W):** fora desta entrega.

**Onde o backlog vive.** A rubrica sugere "Trello ou similar". Cada item do backlog é uma issue no GitHub, com um rótulo de prioridade (`prio: must`, `prio: should`, `prio: could` ou `prio: won't`) e, nos itens Must, um marco do GitHub (It1 · Planejamento ou It2 · Construção). Assim o backlog fica no mesmo lugar que o código e os pull requests. O andamento do dia a dia ficou no quadro Kanban, na aba Kanban do [Kit de Artefatos](../06-gerenciamento-do-projeto/Kit_Artefatos_OS_OFB_2.0.xlsx).

Links: [issues Must][must] · [Should][should] · [Could][could] · [Won't][wont] · [marcos][marcos].

**O que conta como feito.** O item entrou na `main` por um pull request com o pipeline verde, com testes que levam o código da regra ou do defeito no nome (definição de pronto da Ficha 7). A situação abaixo foi conferida no GitHub em 04/12/2026, à noite.

## Must: obrigatório

Tudo o que era Must entrou na Release 2.0, menos uma parte do D08.

| Item | Issue | Situação | Evidência |
| --- | --- | --- | --- |
| F1 · Saldo e vigência na emissão (RN-01, RN-02, RN-03) | [#25][i25] | Feito; issue fechada | PR #29 |
| F2 · Minhas pendências (RN-04) | [#26][i26] | Feito; issue fechada à mão em 04/12 | PR #30, na `main` pelo PR #29 |
| F3 · Alerta de atraso (RN-05) | [#27][i27] | Feito; issue fechada à mão em 04/12 | PR #31, na `main` pelo PR #29 |
| D01 · Python 3.9 do macOS sem `scrypt` | [#1][i1] | Feito; issue fechada | PR #23 |
| D02 · testes no banco de desenvolvimento | [#2][i2] | Feito; issue fechada | PR #23 |
| D03 · emissão sem saldo nem vigência | [#3][i3] | Feito; issue fechada | PR #29 (a própria F1) |
| D04 · valor aceita Infinity, sNaN e 3 casas | [#4][i4] | Feito; issue fechada | PR #29 |
| D05 · edição de contrato sem validação | [#5][i5] | Feito; issue fechada | PR #29 |
| D06 · número repetido gera erro 500 | [#6][i6] | Feito; issue fechada | PR #29 |
| D07 · ambiente diferente em cada máquina | [#7][i7] | Feito; issue fechada | PR #23 |
| D08 · contratada vê, exporta e movimenta ordens de qualquer contrato | [#8][i8] | Feito em parte; issue aberta de propósito | PR #30: a contratada não acessa mais Contratos, Relatórios nem o CSV. O vínculo da contratada com os contratos dela fica para a 3.0, porque o sistema não liga usuário a contrato ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M04). |

## Should: importante

Os defeitos de tela e a rota `/health` entraram na 2.0. Três defeitos com rótulo Should ficaram para a 2.1.

| Item | Issue | Situação | Evidência |
| --- | --- | --- | --- |
| D11 · hora em UTC nas telas | [#11][i11] | Feito; issue fechada à mão em 04/12 | PR #32 |
| D12 · valores, status e CSV fora do padrão brasileiro | [#12][i12] | Feito; issue fechada à mão em 04/12 | PRs #31 e #32 |
| D13 · evidência de 5 espaços aceita | [#13][i13] | Feito; issue fechada | PR #29 |
| D14 · erros crus em inglês | [#14][i14] | Feito; issue fechada à mão em 04/12 | PR #32 |
| D15 · roteiro do README incompleto | [#15][i15] | Feito; issue fechada à mão em 04/12 | PR #33, na `main` pelo PR #35 |
| D16 · fórmula no CSV | [#16][i16] | Feito; issue fechada à mão em 04/12 | PR #32 |
| D18 · ordem sem prazo derruba a lista | [#18][i18] | Feito; issue fechada à mão em 04/12 | PR #31 |
| Rota `/health` (verificação de saúde, Fichas 4 e 8) | sem issue | Feito | PR #32 |
| D09 · limite de login por IP | [#9][i9] | Não entrou; fica para a 2.1 | README, "Limitações conhecidas" |
| D10 · auditoria aceita IP do cliente e não registra falhas | [#10][i10] | Não entrou; fica para a 2.1 | README, "Limitações conhecidas" |
| D22 · chave secreta padrão e senhas de demonstração na tela de login | [#22][i22] | Não entrou; fica para a 2.1 | README, "Limitações conhecidas"; CHANGELOG, "Em aberto" |

Na Ficha 7, D16 e D18 estão no grupo Should dos defeitos de tela, mas os rótulos dessas issues ainda dizem `prio: could`.

## Could: desejável

Nada do grupo Could entrou na 2.0.

| Item | Issue | Situação | Motivo registrado |
| --- | --- | --- | --- |
| Glosa com valor (e o valor líquido a pagar) e cancelamento de OS/OFB | sem issue | Fica para a 2.1 | Mexe no meio da esteira e precisaria devolver saldo ao contrato (Ficha 7). |
| D17 · clique duplo em "Registrar etapa" grava duas vezes | [#17][i17] | Fica para a 2.1 | rótulo `prio: could` |
| D19 · busca trata `%` e `_` como curingas e não acha maiúsculas acentuadas | [#19][i19] | Fica para a 2.1 | rótulo `prio: could` |
| D20 · Bootstrap do CDN sem verificação de integridade | [#20][i20] | Fica para a 2.1 | rótulo `prio: could` |

## Won't: fora desta entrega

| Item | Issue | Para quando | Motivo registrado |
| --- | --- | --- | --- |
| Fiscais designados por contrato, anexos de evidência, termos de recebimento em PDF, notificações por e-mail e segregação de funções (D21, issue [#21][i21]) | só o D21 tem issue | 3.0 | Grandes demais para seis dias (Ficha 7). A regra e o teste da segregação de funções entram com o vínculo entre usuário e contrato. |
| Resto do D08: vínculo da contratada com os contratos dela | [#8][i8] | 3.0 | O sistema não liga usuário a contrato (M04). |
| Publicação na nuvem | sem issue | não definido | Listada como fora do escopo na Ficha 7 e no [A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md). |

O README registra ainda duas limitações da esteira que ficam para a 2.1: depois de "Pendência documental", a ordem continua na fila do fiscal administrativo, embora quem precise agir seja a contratada; e a ordem em correção ainda não tem prazo próprio.

## Como a prioridade foi usada

- **O Must é o objetivo do projeto.** O Termo de Abertura ([A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md)) pede a v2.0.0 com F1, F2 e F3 e os defeitos D01 a D08 corrigidos, com a suíte verde no pipeline.
- **A prioridade protege a data.** Pelo risco R1 ([A07](../06-gerenciamento-do-projeto/A07-riscos.md)), se o trabalho atrasar, corta-se escopo, nunca a data. Nenhum item Must foi cortado; o D08 ficou em parte (M04).
- **Toda mudança de escopo passa pelo [A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md).** Das onze mudanças registradas, nenhuma aumentou o escopo: a M04 e a M09 reduzem o escopo, e as outras mudam o processo de trabalho.

As issues #26 (F2), #27 (F3), #11, #12, #14, #15, #16 e #18 foram fechadas à mão em 04/12, às 23:38. O código delas já estava na `main`, mas os PRs #30 a #33 foram juntados nas branches da pilha, e não na `main`, e o GitHub só fecha uma issue sozinho quando o PR entra na branch principal.

**Por que D09, D10, D22, D17, D19 e D20 ficaram para a 2.1.** O motivo está nas regras do plano de 01/12 (documento da proposta, fora do repositório). Pela regra de prioridade, Should é "o resto de severidade média e o que aparece na demonstração ou no README", e Could é baixa severidade. E pela linha de corte, "os itens Should só entram se a reserva de horas do A05 permitir". Com F1, F2 e F3 prontos, a reserva deu para os defeitos que aparecem nas telas e no README (D11, D12, D14 e D15), e D16 e D18 entraram nos mesmos PRs das telas (#31 e #32). D09 (limite de login) e D10 (auditoria de falhas de login) não aparecem no roteiro; D22 ficou porque as senhas na tela de login servem à demonstração em sala (README); e D17, D19 e D20 são de baixa severidade. O plano não registra a escolha defeito por defeito, mas são essas regras que explicam por que esses seis ficaram para a 2.1.

Referência: SOMMERVILLE (2018), cap. 4 (gestão e priorização de requisitos) e cap. 9 (evolução de software).

[must]: https://github.com/vitorzago1/os-ofb-ceub/issues?q=is%3Aissue+label%3A%22prio%3A+must%22
[should]: https://github.com/vitorzago1/os-ofb-ceub/issues?q=is%3Aissue+label%3A%22prio%3A+should%22
[could]: https://github.com/vitorzago1/os-ofb-ceub/issues?q=is%3Aissue+label%3A%22prio%3A+could%22
[wont]: https://github.com/vitorzago1/os-ofb-ceub/issues?q=is%3Aissue+label%3A%22prio%3A+won%27t%22
[marcos]: https://github.com/vitorzago1/os-ofb-ceub/milestones?state=all
[i1]: https://github.com/vitorzago1/os-ofb-ceub/issues/1
[i2]: https://github.com/vitorzago1/os-ofb-ceub/issues/2
[i3]: https://github.com/vitorzago1/os-ofb-ceub/issues/3
[i4]: https://github.com/vitorzago1/os-ofb-ceub/issues/4
[i5]: https://github.com/vitorzago1/os-ofb-ceub/issues/5
[i6]: https://github.com/vitorzago1/os-ofb-ceub/issues/6
[i7]: https://github.com/vitorzago1/os-ofb-ceub/issues/7
[i8]: https://github.com/vitorzago1/os-ofb-ceub/issues/8
[i9]: https://github.com/vitorzago1/os-ofb-ceub/issues/9
[i10]: https://github.com/vitorzago1/os-ofb-ceub/issues/10
[i11]: https://github.com/vitorzago1/os-ofb-ceub/issues/11
[i12]: https://github.com/vitorzago1/os-ofb-ceub/issues/12
[i13]: https://github.com/vitorzago1/os-ofb-ceub/issues/13
[i14]: https://github.com/vitorzago1/os-ofb-ceub/issues/14
[i15]: https://github.com/vitorzago1/os-ofb-ceub/issues/15
[i16]: https://github.com/vitorzago1/os-ofb-ceub/issues/16
[i17]: https://github.com/vitorzago1/os-ofb-ceub/issues/17
[i18]: https://github.com/vitorzago1/os-ofb-ceub/issues/18
[i19]: https://github.com/vitorzago1/os-ofb-ceub/issues/19
[i20]: https://github.com/vitorzago1/os-ofb-ceub/issues/20
[i21]: https://github.com/vitorzago1/os-ofb-ceub/issues/21
[i22]: https://github.com/vitorzago1/os-ofb-ceub/issues/22
[i25]: https://github.com/vitorzago1/os-ofb-ceub/issues/25
[i26]: https://github.com/vitorzago1/os-ofb-ceub/issues/26
[i27]: https://github.com/vitorzago1/os-ofb-ceub/issues/27
