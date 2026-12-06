# Matriz de rastreabilidade: requisito → código → teste (Ficha 3)

Esta matriz liga cada requisito ao código que o implementa e aos testes que o protegem. A regra é simples: todo teste protege um requisito, e todo requisito crítico tem pelo menos um teste.

**Como ler.**

- A maioria dos testes leva no nome o código da regra ou do defeito (`test_rn01_...`, `test_d04_...`), e `pytest -k rn01` roda esses. Alguns não têm o código no nome, como `test_hoje_segue_o_horario_de_brasilia` (RN-02) e os testes do D01, do D02 e parte dos do D12. Por isso a lista completa é a das tabelas abaixo, e não só o `-k`.
- A coluna "Onde entrou" mostra o PR que trouxe o código e o teste. A [linha do tempo](01-linha-do-tempo.md) mostra quando cada PR entrou na `main`.
- Evidência: todos os testes abaixo rodam no pipeline do GitHub Actions a cada push na `main` e a cada pull request.

**Para que serve.** A rastreabilidade permite avaliar o impacto de uma mudança antes de fazê-la (Sommerville, 2018, cap. 4). Exemplo: para mudar a RN-02, a tabela mostra a função a alterar e os seis testes que vão conferir a mudança.

## Regras de negócio da Release 2.0

As regras vêm das histórias F1, F2 e F3 (issues #25 a #27), descritas em [histórias de usuário](../02-processo-e-requisitos/03-historias-de-usuario.md).

| ID | Regra ou história | Código relacionado | Testes automatizados | Onde entrou |
| --- | --- | --- | --- | --- |
| RN-01 | O valor da nova OS/OFB não pode passar do saldo do contrato. Saldo = valor total − soma das ordens já emitidas. | `services.py`: `saldo()`, `validar_emissao()`; `app.py`: rota `order_new` | `test_rn01_valor_igual_ao_saldo_passa`, `test_rn01_valor_acima_do_saldo_e_bloqueado`, `test_rn01_saldo_soma_centavos_sem_erro_de_arredondamento`, `test_rn01_emissao_acima_do_saldo_nao_grava_e_mostra_o_aviso`, `test_rn01_emissao_dentro_do_saldo_grava` | PR #29, issue #25 (F1) |
| RN-02 | O prazo fica entre a emissão (ou o início da vigência, se for depois) e o fim da vigência. Contrato vencido não recebe ordem. | `services.py`: `validar_emissao()`, `hoje_brasilia()` | `test_rn02_prazo_igual_a_hoje_passa_e_ontem_bloqueia`, `test_rn02_prazo_igual_ao_fim_passa_e_o_dia_seguinte_bloqueia`, `test_rn02_prazo_antes_do_inicio_da_vigencia_e_bloqueado`, `test_rn02_contrato_vencido_nao_recebe_ordem`, `test_rn02_emissao_com_prazo_vencido_nao_grava`, `test_hoje_segue_o_horario_de_brasilia` | PR #29, issue #25 (F1) |
| RN-03 | Na edição do contrato, o valor total não fica abaixo do comprometido e a vigência não termina antes do maior prazo emitido. | `services.py`: `validar_edicao_contrato()`; `app.py`: rota `contract_edit` | `test_rn03_reducao_abaixo_do_comprometido_e_bloqueada`, `test_rn03_vigencia_antes_do_maior_prazo_e_bloqueada`, `test_rn03_edicao_abaixo_do_comprometido_nao_grava` | PR #29, issue #25 (F1) |
| F1 (tela) | A lista de contratos mostra Comprometido e Saldo; o formulário de emissão mostra o saldo de cada contrato. | `templates/contracts.html`, rota `order_new` | `test_lista_de_contratos_mostra_comprometido_e_saldo`, `test_roteiro_demo` (passos 1 a 3) | PR #29 |
| RN-04 | Uma ordem é pendência de um papel quando o status atual tem pelo menos uma ação permitida a esse papel. Ordem paga nunca é pendência. | `workflow.py`: `acoes_permitidas()`; `app.py`: `pendencias_do_papel()`, rota `/pendencias`, contador do menu | `test_rn04_pendencias_por_papel` (6 papéis), `test_rn04_contratada_ve_a_acao_objeto_entregue`, `test_rn04_recebimento_provisorio_aparece_so_para_o_fiscal_tecnico`, `test_rn04_menu_mostra_o_total_de_pendencias`, `test_rn04_admin_ve_todas_em_aberto`, `test_rn04_ordenacao_pelo_prazo_mais_proximo` | PR #30, issue #26 (F2) |
| RN-05 | A ordem está atrasada quando hoje passou do prazo e o status ainda é "emitida". Dias de atraso = hoje − prazo. | `services.py`: `esta_atrasada()`, `dias_de_atraso()`; painel e filtro `?atrasadas=1` | `test_rn05_emitida_vencida_esta_atrasada`, `test_rn05_prazo_hoje_ainda_nao_esta_atrasada`, `test_rn05_entregue_nao_esta_atrasada` (3 status), `test_rn05_ordem_sem_prazo_nao_esta_atrasada`, `test_rn05_lista_mostra_atrasada_ha_1_dia`, `test_rn05_painel_conta_as_atrasadas`, `test_rn05_filtro_so_atrasadas`, `test_rn05_atrasadas_vem_primeiro_nas_pendencias` | PR #31, issue #27 (F3) |

## Requisitos da v1.0.0 e requisitos de apoio

RF-01 a RF-03 já existiam na v1.0.0, o sistema do professor; os testes deles conferem que a evolução não quebrou o que já funcionava. RF-04 (`/health`) e a linha "Demo" entraram na Release 2.0, como apoio à sustentação e à apresentação.

| ID | Requisito | Código relacionado | Testes automatizados | Onde entrou |
| --- | --- | --- | --- | --- |
| RF-01 | A senha do usuário nunca é guardada em texto puro (exemplo da Ficha 3). | `models.py`: `User.set_password()` | `test_senha_nao_fica_em_texto_puro` | PR #23 |
| RF-02 | Só usuário autenticado acessa o sistema. | `app.py`: `@login_required`, rota `login_view` | `test_login_page`, `test_protected_redirect`, `test_login_and_dashboard` (os 3 testes originais) | v1.0.0 |
| RF-03 | Esteira de fiscalização: cada status tem as ações e os papéis certos, de "emitida" a "paga", com as três voltas (não conformidade, não aderência, pendência documental). | `workflow.py`: `TRANSITIONS`, `acoes_permitidas()`; `app.py`: rota `transition` | `test_fluxo_completo_de_emitida_ate_paga`, `test_as_tres_voltas_da_esteira` (4 casos, 3 voltas), `test_matriz_papel_status_acao` (6 papéis), `test_papel_sem_permissao_recebe_aviso_e_a_ordem_nao_muda`, `test_evidencia_curta_nao_registra_a_etapa`, `test_ordem_paga_nao_tem_acao_para_ninguem`, `test_trilha_fica_em_ordem_quando_duas_etapas_tem_a_mesma_hora` | PR #28 (caracterização) e PR #32 (ordem da trilha) |
| RF-04 | Verificação de saúde para monitoramento (Fichas 4 e 8). | `app.py`: rota `/health` | `test_health_responde_sem_login_e_mostra_a_versao`, `test_health_avisa_quando_o_banco_cai` | PR #32 |
| Demo | O roteiro da apresentação funciona com os dados do seed. | `dados_demo.py`, comando `flask --app app seed` | `test_roteiro_demo` | PR #31 |

## Defeitos tratados

Cada defeito de comportamento ganhou um teste que falhava no código anterior e passa depois da correção. D01 e D07 são defeitos de ambiente: a prova deles é o pipeline rodando em Python 3.12 e o teste de retomada num clone novo, feito pela ferramenta de IA (M08).

| Defeito | Issue | Correção | Testes ou evidência | PR |
| --- | --- | --- | --- | --- |
| D01 Python 3.9 do macOS sem `scrypt` | #1 | Python 3.12 fixado em `.python-version` | `test_python_tem_scrypt_para_o_hash_de_senha`; pipeline em 3.12 | #23 |
| D02 Testes no banco de desenvolvimento | #2 | Seed vira comando; banco em memória por teste | `test_testes_usam_banco_em_memoria`, `test_seed_pode_rodar_de_novo_sem_duplicar_usuarios`, `test_comando_seed_prepara_o_banco` | #23 |
| D03 Emissão sem saldo nem vigência | #3 | A própria F1 (RN-01 e RN-02) | testes de RN-01 e RN-02 | #29 |
| D04 Valor aceita Infinity, sNaN e 3 casas | #4 | Validador `valor_em_reais` | `test_d04_valor_invalido_e_recusado_sem_erro_500` (7 valores), `test_d04_um_centavo_e_aceito` | #29 |
| D05 Edição de contrato sem validação | #5 | Mesma validação do cadastro | `test_d05_edicao_com_fim_antes_do_inicio_e_recusada`, `test_d05_edicao_tira_os_espacos_do_numero` | #29 |
| D06 Número repetido gera erro 500 | #6 | Checagem antes de gravar | `test_d06_contrato_com_numero_repetido_mostra_aviso`, `test_d06_ordem_com_numero_repetido_mostra_aviso` | #29 |
| D07 Ambiente diferente em cada máquina | #7 | Versões fixadas, `requirements-dev.txt`, `.gitignore` | pipeline; teste de retomada | #23 |
| D08 Contratada vê, exporta e movimenta ordens de qualquer contrato (feito em parte: Contratos, Relatórios e CSV bloqueados) | #8 | `@roles` e menu; vínculo por contrato fica para a 3.0 | `test_d08_contratada_nao_acessa_contratos_nem_relatorios` (3 rotas), `test_d08_menu_da_contratada_esconde_contratos_e_relatorios` | #30 |
| D11 Hora em UTC nas telas | #11 | Filtro `data_hora` com o horário de Brasília | `test_d11_hora_em_utc_aparece_no_horario_de_brasilia`, `test_d11_trilha_da_ordem_mostra_o_horario_de_brasilia` | #32 |
| D12 Valores, status e CSV fora do padrão brasileiro | #12 | Filtros `brl` e `rotulo_status`; CSV com ponto e vírgula | `test_valores_em_reais_no_padrao_brasileiro_em_todas_as_telas`, `test_brl_formata_no_padrao_brasileiro`, `test_d12_todo_status_papel_e_acao_tem_nome_por_extenso`, `test_d12_status_aparece_por_extenso_na_lista`, `test_d12_csv_usa_ponto_e_virgula_e_virgula_decimal` | #31 e #32 |
| D13 Evidência de 5 espaços aceita | #13 | Tirar espaços antes de validar | `test_d13_evidencia_com_espacos_nao_registra_a_etapa` | #29 |
| D14 Erros crus em inglês | #14 | Telas de erro para CSRF e 500 | `test_d14_formulario_sem_token_mostra_a_tela_de_erro`, `test_d14_erro_inesperado_mostra_a_tela_de_erro` | #32 |
| D15 Roteiro do README incompleto | #15 | Roteiro reescrito com todos os passos da esteira | revisão no PR; o roteiro da apresentação é executado por `test_roteiro_demo` | #33 |
| D16 Fórmula no CSV | #16 | Função `celula_segura` | `test_d16_celula_que_viraria_formula_ganha_apostrofo` (4 casos), `test_d16_texto_comum_fica_igual`, `test_d16_csv_neutraliza_formula_na_descricao` | #32 |
| D18 Ordem sem prazo derruba a lista | #18 | "sem prazo" nos templates | `test_d18_ordem_sem_prazo_nao_derruba_as_telas` | #31 |

Continuam abertos, para a 2.1 ou a 3.0: D08 na parte do vínculo com o contrato (#8), D09 (#9), D10 (#10), D17 (#17), D19 (#19), D20 (#20), D21 (#21) e D22 (#22). Ver "Limitações conhecidas" no [README](../../README.md) e o [backlog MoSCoW](../02-processo-e-requisitos/04-backlog-moscow.md).

## As três perguntas da Ficha 3

**Requisito crítico ainda sem teste:** a segregação de funções (D21). Hoje o admin pode executar todos os passos, inclusive os da contratada. Como essa regra não existe no sistema, também não há teste para ela; a regra e o teste entram junto com o vínculo entre usuário e contrato, na 3.0. O limite de tentativas de login (D09) também não tem teste e continua aberto.

**Teste que não aponta requisito identificado:** na v1.0.0, `test_login_page` só conferia um texto da página. Agora ele aponta o RF-02 (acesso autenticado). Os testes de formatação (`test_brl_...`) apontam o D12. Nenhum teste ficou sem linha nesta matriz.

**Correção de rastreabilidade e responsável:** quem abre um PR com regra nova acrescenta a linha aqui, no mesmo PR. O Gabriel mantém a matriz; o Vitor confere, na revisão, se cada teste novo leva o código da regra no nome.

Referências: SOMMERVILLE (2018), cap. 4 (Engenharia de requisitos) e cap. 8 (Teste de software).
