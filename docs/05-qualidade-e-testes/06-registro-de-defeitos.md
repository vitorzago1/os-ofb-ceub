# Registro de defeitos

Os 22 defeitos encontrados na v1.0.0 estão registrados como **issues no GitHub**, de [#1](https://github.com/vitorzago1/os-ofb-ceub/issues/1) a [#22](https://github.com/vitorzago1/os-ofb-ceub/issues/22), com os códigos D01 a D22. Eles saíram da análise do código da v1.0.0, feita com o Claude Code (README, "Uso de inteligência artificial"), e foram registrados em 01/12/2026, entre 13:27 e 13:28, pela conta do Vitor. Cada issue traz o trecho do código original (tag `v1.0.0`) como evidência.

Fonte dos dados abaixo: `gh issue list --state all --limit 100 --json number,title,state,labels,closedAt` e `gh issue view`, consultados em 04/12/2026, entre 23:05 e 23:15. Às 23:38, as issues #11, #12, #14, #15, #16 e #18 foram fechadas à mão (ver abaixo), e as tabelas já mostram isso. Os PRs de correção e os testes vêm dos próprios PRs ("Closes #n") e da [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md).

## Resumo

| Situação | Quantidade | Defeitos |
| --- | --- | --- |
| Fechada no GitHub | 14 | D01, D02, D03, D04, D05, D06, D07, D11, D12, D13, D14, D15, D16, D18 |
| Aberta, corrigida em parte | 1 | D08 |
| Aberta, sem correção | 7 | D09, D10, D17, D19, D20, D21, D22 |
| **Total** | **22** | **8 abertas e 14 fechadas no GitHub** |

- **Por severidade:** 3 altas (D01, D03, D08), 9 médias e 10 baixas.
- **Por prioridade (MoSCoW):** 8 Must (D01 a D08), 8 Should, 5 Could e 1 Won't (D21).
- Dos 8 defeitos Must, 7 foram corrigidos por completo. O D08 foi corrigido em parte, por decisão do grupo ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M04).

## Tabela dos defeitos

Rótulos usados: `sev:` é a severidade, `prio:` é a prioridade MoSCoW. "Situação" é o estado da issue no GitHub em 04/12/2026.

| ID | Issue | Título | Severidade | Prioridade | Situação | Correção | Teste ou evidência |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D01 | [#1](https://github.com/vitorzago1/os-ofb-ceub/issues/1) | Sistema não sobe no Python 3.9 do macOS: falta hashlib.scrypt (deveria subir em qualquer máquina) | alta | must | fechada em 03/12 | PR #23 | `test_python_tem_scrypt_para_o_hash_de_senha`; pipeline em Python 3.12 |
| D02 | [#2](https://github.com/vitorzago1/os-ofb-ceub/issues/2) | Testes usam o banco de desenvolvimento e estado global (deveriam ser isolados) | média | must | fechada em 03/12 | PR #23 | `test_testes_usam_banco_em_memoria`, `test_seed_pode_rodar_de_novo_sem_duplicar_usuarios`, `test_comando_seed_prepara_o_banco` |
| D03 | [#3](https://github.com/vitorzago1/os-ofb-ceub/issues/3) | Emissão aceita OS maior que o contrato, prazo no passado e contrato vencido (deveria validar saldo e vigência) | alta | must | fechada em 04/12 | PR #29 | testes de RN-01 e RN-02 (`test_rn01_...`, `test_rn02_...`) |
| D04 | [#4](https://github.com/vitorzago1/os-ofb-ceub/issues/4) | Valor aceita Infinity e mais de 2 casas, sNaN gera erro 500 e zero é recusado (deveria aceitar só números finitos) | média | must | fechada em 04/12 | PR #29 | `test_d04_valor_invalido_e_recusado_sem_erro_500` (7 valores), `test_d04_um_centavo_e_aceito` |
| D05 | [#5](https://github.com/vitorzago1/os-ofb-ceub/issues/5) | Editar contrato aceita fim antes do início e grava espaços no número (deveria validar como o cadastro) | média | must | fechada em 04/12 | PR #29 | `test_d05_edicao_com_fim_antes_do_inicio_e_recusada`, `test_d05_edicao_tira_os_espacos_do_numero` |
| D06 | [#6](https://github.com/vitorzago1/os-ofb-ceub/issues/6) | Número repetido de contrato ou de OS gera erro 500 (deveria mostrar aviso no formulário) | média | must | fechada em 04/12 | PR #29 | `test_d06_contrato_com_numero_repetido_mostra_aviso`, `test_d06_ordem_com_numero_repetido_mostra_aviso` |
| D07 | [#7](https://github.com/vitorzago1/os-ofb-ceub/issues/7) | Ambiente muda conforme a máquina: versões e Python sem fixar, sem .gitignore (deveria instalar sempre igual) | baixa | must | fechada em 03/12 | PR #23 | pipeline; teste de retomada |
| D08 | [#8](https://github.com/vitorzago1/os-ofb-ceub/issues/8) | Contratada vê, exporta e movimenta ordens de qualquer contrato (deveria agir só nos contratos dela) | alta | must | aberta (corrigida em parte) | PR #30 ("Refs #8") | `test_d08_contratada_nao_acessa_contratos_nem_relatorios` (3 rotas), `test_d08_menu_da_contratada_esconde_contratos_e_relatorios`. O vínculo com o contrato fica para a 3.0 (M04) |
| D09 | [#9](https://github.com/vitorzago1/os-ofb-ceub/issues/9) | Limite de login zera com qualquer login válido e bloqueia o IP inteiro (deveria limitar por usuário) | média | should | aberta | — | sem teste; fica para a 2.1 (backlog e CHANGELOG) |
| D10 | [#10](https://github.com/vitorzago1/os-ofb-ceub/issues/10) | Auditoria aceita IP informado pelo cliente e não registra falhas (deveria ser confiável e completa) | média | should | aberta | — | fica para a 2.1 (backlog e CHANGELOG) |
| D11 | [#11](https://github.com/vitorzago1/os-ofb-ceub/issues/11) | Trilha e auditoria mostram hora UTC, 3 horas à frente (deveriam mostrar horário de Brasília) | média | should | fechada em 04/12 | PR #32 | `test_d11_hora_em_utc_aparece_no_horario_de_brasilia`, `test_d11_trilha_da_ordem_mostra_o_horario_de_brasilia` |
| D12 | [#12](https://github.com/vitorzago1/os-ofb-ceub/issues/12) | Valores em dois formatos, status sem acento e CSV numa coluna só no Excel (deveria seguir o padrão brasileiro) | baixa | should | fechada em 04/12 | PRs #31 e #32 | `test_valores_em_reais_no_padrao_brasileiro_em_todas_as_telas`, `test_brl_formata_no_padrao_brasileiro`, `test_d12_todo_status_papel_e_acao_tem_nome_por_extenso`, `test_d12_status_aparece_por_extenso_na_lista`, `test_d12_csv_usa_ponto_e_virgula_e_virgula_decimal` |
| D13 | [#13](https://github.com/vitorzago1/os-ofb-ceub/issues/13) | Evidência de 5 caracteres aceita espaços (deveria contar só texto) | baixa | should | fechada em 04/12 | PR #29 | `test_d13_evidencia_com_espacos_nao_registra_a_etapa` |
| D14 | [#14](https://github.com/vitorzago1/os-ofb-ceub/issues/14) | CSRF expirado e erro 500 aparecem como página crua em inglês (deveriam usar a tela de erro do sistema) | baixa | should | fechada em 04/12 | PR #32 | `test_d14_formulario_sem_token_mostra_a_tela_de_erro`, `test_d14_erro_inesperado_mostra_a_tela_de_erro` |
| D15 | [#15](https://github.com/vitorzago1/os-ofb-ceub/issues/15) | Roteiro de demonstração do README não bate com o workflow (deveria listar todos os passos) | baixa | should | fechada em 04/12 | PR #33 | revisão no PR; o roteiro da apresentação é executado por `test_roteiro_demo` |
| D16 | [#16](https://github.com/vitorzago1/os-ofb-ceub/issues/16) | Texto iniciado por = vira fórmula ao abrir o CSV (deveria ser neutralizado) | baixa | could | fechada em 04/12 | PR #32 | `test_d16_celula_que_viraria_formula_ganha_apostrofo` (4 casos), `test_d16_texto_comum_fica_igual`, `test_d16_csv_neutraliza_formula_na_descricao` |
| D17 | [#17](https://github.com/vitorzago1/os-ofb-ceub/issues/17) | Clique duplo em Registrar etapa pode gravar o passo duas vezes (deveria gravar uma vez) | baixa | could | aberta | — | fica para a 2.1 (backlog e CHANGELOG) |
| D18 | [#18](https://github.com/vitorzago1/os-ofb-ceub/issues/18) | Ordem sem prazo derruba a lista com erro 500 (deveria aparecer sem prazo) | baixa | could | fechada em 04/12 | PR #31 | `test_d18_ordem_sem_prazo_nao_derruba_as_telas` |
| D19 | [#19](https://github.com/vitorzago1/os-ofb-ceub/issues/19) | Busca trata `%` e `_` como curingas e não acha maiúsculas acentuadas (deveria buscar o texto digitado) | baixa | could | aberta | — | fica para a 2.1 (backlog e CHANGELOG) |
| D20 | [#20](https://github.com/vitorzago1/os-ofb-ceub/issues/20) | Bootstrap do CDN sem verificação de integridade e CSP ampla (deveria travar o arquivo exato) | baixa | could | aberta | — | fica para a 2.1 (backlog e CHANGELOG) |
| D21 | [#21](https://github.com/vitorzago1/os-ofb-ceub/issues/21) | Admin executa todos os passos e o mesmo fiscal faz recebimento provisório e definitivo (deveria haver segregação) | média | won't | aberta | — | sem regra, então sem teste; débito para a 3.0 |
| D22 | [#22](https://github.com/vitorzago1/os-ofb-ceub/issues/22) | Chave secreta padrão e senhas de demonstração no código e na tela de login (deveriam vir do ambiente) | média | should | aberta | — | limitação conhecida no README; usar um `.env` com `SECRET_KEY` própria |

Os títulos são os das issues, sem o prefixo `[Dxx]`. Todas as 22 têm também o rótulo `bug` e pelo menos um rótulo de módulo (`mod:`). Segundo a matriz de rastreabilidade, cada defeito de comportamento ganhou um teste que falhava no código anterior e passa depois da correção; D01 e D07 são de ambiente, e a prova deles é o pipeline em Python 3.12 e o teste de retomada.

## Issues corrigidas que foram fechadas à mão

Seis issues de defeito (#11, #12, #14, #15, #16 e #18) ficaram abertas no GitHub, embora a correção e os testes já estivessem na `main`. Os testes delas (no caso do D15, o `test_roteiro_demo`) passaram na execução de 04/12/2026 (ver [03](03-testes-automatizados-e-resultados.md)).

**Por que não fecharam sozinhas:** os PRs #31, #32 e #33 tinham "Closes #n" na descrição, mas foram juntados em outras branches da pilha, e não na `main`. O GitHub só fecha a issue automaticamente quando o PR entra na branch principal. O código chegou à `main` depois, pelos PRs #29 e #35. O mesmo aconteceu com as histórias F2 (#26, PR #30) e F3 (#27, PR #31).

**Como ficou:** em 04/12, às 23:38, as oito issues foram fechadas à mão pela conta do Vitor, que responde pelas issues ([A06](../06-gerenciamento-do-projeto/A06-raci.md)). Cada uma ganhou um comentário com o PR da correção, o PR que levou o código à `main` e os testes. O placar no GitHub ficou em 14 defeitos fechados e 8 abertos.

## Abertos que ficam para depois

Do README, seção "Limitações conhecidas". O que fica para a 2.1 está registrado no [backlog](../02-processo-e-requisitos/04-backlog-moscow.md) e no CHANGELOG; no GitHub, essas issues continuam abertas, mas ainda sem marco de versão (os marcos que existem são It1, It2 e It3):

| Defeito | Para quando | Motivo |
| --- | --- | --- |
| D08, parte do vínculo com o contrato | 3.0 | o sistema não liga usuário a contrato; a contratada já não acessa Contratos nem Relatórios, mas ainda vê ordens de todos os contratos (M04) |
| D21, segregação de funções | 3.0 | registrado como débito; a regra e o teste entram junto com o vínculo entre usuário e contrato |
| D22, credenciais de demonstração | 2.1 | chave secreta padrão no código e senhas na tela de login; as senhas servem à demonstração em sala, e a orientação é usar um `.env` com `SECRET_KEY` própria |
| D09, D10, D17, D19 e D20 | 2.1 | limite de login, auditoria de falhas de login, clique duplo, busca e integridade do Bootstrap |

## Como registrar um defeito

1. Abra uma issue no GitHub com o modelo **Defeito** ([`.github/ISSUE_TEMPLATE/defeito.md`](../../.github/ISSUE_TEMPLATE/defeito.md)). O modelo já põe o rótulo `bug`.
2. Escreva o título no formato `[Dxx] o que acontece (deveria o que é esperado)`.
3. Preencha as seções do modelo: **Obtido → esperado**, **Como reproduzir** (passo a passo), **Evidência** (arquivo e trecho, print ou saída do terminal), **Severidade** (alta, média ou baixa), **Módulo**, **Correção proposta** e **Teste que prova a correção**.
4. Ponha os rótulos de severidade (`sev: alta`, `sev: média`, `sev: baixa`), de prioridade MoSCoW (`prio: must`, `prio: should`, `prio: could`, `prio: won't`) e de módulo (`mod: ordens`, `mod: telas` etc.).
5. Para corrigir: crie uma branch, escreva primeiro o teste `test_dXX_...` que mostra o defeito, faça a correção e abra o PR com `Closes #n` na descrição. Com o check `testes` verde, o PR entra na `main` e o GitHub fecha a issue. Se o PR for para outra branch (PR em pilha), feche a issue à mão depois que o código chegar à `main`.
6. Acrescente a linha do defeito na [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md), no mesmo PR.

As 22 issues seguem esse formato: obtido → esperado, severidade, módulo, prioridade, como reproduzir, evidência no código da v1.0.0, correção proposta e teste que prova a correção.
