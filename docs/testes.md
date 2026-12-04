# Testes: estratégia e planilha de casos

## Como rodar

```bash
pip install -r requirements-dev.txt
pytest                      # todos os testes
pytest --cov                # com cobertura de linha e de ramo, por arquivo
pytest -k rn01              # só os testes de uma regra
pytest tests/test_f3_atraso.py   # só um arquivo
```

Os testes usam um banco SQLite em memória, criado do zero em cada teste pela fixture `ambiente_isolado` (`tests/conftest.py`). Eles nunca tocam no `os_ofb.db`. O GitHub Actions roda `pytest --cov` a cada push e a cada pull request e guarda o relatório `coverage.xml` como artefato.

## Números da Release 2.0

| Arquivo | Testes |
| --- | --- |
| `tests/test_app.py` (os 3 originais da v1.0.0) | 3 |
| `tests/test_ambiente.py` (D01, D02, RF-01, `/health`) | 7 |
| `tests/test_caracterizacao.py` (esteira antes da refatoração) | 14 |
| `tests/test_f1_saldo_vigencia.py` (RN-01, RN-02, RN-03) | 17 |
| `tests/test_f2_pendencias.py` (RN-04, D08) | 15 |
| `tests/test_f3_atraso.py` (RN-05, D18) | 11 |
| `tests/test_defeitos.py` (D04, D05, D06, D11, D12, D13, D14, D16 e ordem da trilha) | 27 |
| `tests/test_roteiro_demo.py` (roteiro da apresentação) | 1 |
| **Total** | **95** |

Cobertura medida com `pytest --cov` (linha e ramo):

| Arquivo | Cobertura |
| --- | --- |
| `app.py` | 90% |
| `models.py` | 100% |
| `services.py` | 100% |
| `workflow.py` | 100% |
| `forms.py` | 96% |
| `dados_demo.py` | 95% |
| `config.py` | 100% |
| **Total** | **93%** |

A meta da disciplina é 70% em `app.py` e `models.py`.

## Estratégia

Os testes seguem os níveis de Sommerville (2018, cap. 8) e as técnicas de projeto de casos de Polo (2020):

| Nível | O que testa | Exemplo |
| --- | --- | --- |
| Unidade | uma função de regra, sem banco e sem navegador, com data fixa (`HOJE = 04/12/2026`) | `test_rn01_valor_acima_do_saldo_e_bloqueado` |
| Integração | a rota inteira: login, formulário, banco e HTML da resposta, com o `test_client` do Flask | `test_rn01_emissao_acima_do_saldo_nao_grava_e_mostra_o_aviso` |
| Sistema (ponta a ponta) | o roteiro da apresentação, passo a passo, com os dados do seed | `test_roteiro_demo` |
| Regressão | o comportamento da v1.0.0, registrado antes de mexer no código | `tests/test_caracterizacao.py` |

| Técnica | Onde foi usada |
| --- | --- |
| Valores-limite | valor igual ao saldo e um centavo acima (RN-01); prazo hoje e ontem, prazo no fim e no dia seguinte (RN-02); comprometido exato e um centavo abaixo (RN-03); prazo hoje e ontem (RN-05) |
| Partição de equivalência | valores inválidos do D04 (infinito, NaN, 3 casas, zero, negativo, grande demais) contra o menor válido, R$ 0,01 |
| Tabela de decisão | matriz papel × status × ação: 6 papéis contra 12 status (`test_matriz_papel_status_acao`, `test_rn04_pendencias_por_papel`) |
| Teste de defeito | cada defeito ganhou um teste que falhava antes da correção e passa depois (`test_dXX_...`) |

## Planilha de casos de teste

Resultado de todos: **passou** no pipeline do último commit. Para conferir um caso, rode `pytest -k <nome do teste>`.

| ID | Requisito | Caso | Entrada | Resultado esperado | Teste automatizado |
| --- | --- | --- | --- | --- | --- |
| CT-01 | RN-01 | Valor igual ao saldo | contrato de R$ 250.000 com R$ 200.000 emitidos; OS de R$ 50.000,00 | emite (lista de erros vazia) | `test_rn01_valor_igual_ao_saldo_passa` |
| CT-02 | RN-01 | Um centavo acima do saldo | mesmo contrato; OS de R$ 50.000,01 | bloqueia: "Valor excede o saldo de R$ 50.000,00." | `test_rn01_valor_acima_do_saldo_e_bloqueado` |
| CT-03 | RN-01 | Soma com centavos | contrato de R$ 1,00; ordens de 0,10, 0,20 e 0,70 | saldo exatamente R$ 0,00 | `test_rn01_saldo_soma_centavos_sem_erro_de_arredondamento` |
| CT-04 | RN-01 | Emissão acima do saldo pela tela | gestor envia OS de R$ 1.000,01 com saldo de R$ 1.000,00 | nada é gravado; aviso na tela | `test_rn01_emissao_acima_do_saldo_nao_grava_e_mostra_o_aviso` |
| CT-05 | RN-01 | Emissão dentro do saldo pela tela | OS de R$ 1.000,00 com saldo de R$ 1.000,00 | ordem gravada | `test_rn01_emissao_dentro_do_saldo_grava` |
| CT-06 | RN-02 | Prazo hoje e ontem | prazo 04/12/2026 e 03/12/2026, hoje 04/12/2026 | hoje passa; ontem bloqueia | `test_rn02_prazo_igual_a_hoje_passa_e_ontem_bloqueia` |
| CT-07 | RN-02 | Prazo no fim da vigência e depois | vigência até 31/12/2026; prazos 31/12/2026 e 15/01/2027 | fim passa; depois bloqueia | `test_rn02_prazo_igual_ao_fim_passa_e_o_dia_seguinte_bloqueia` |
| CT-08 | RN-02 | Prazo antes do início da vigência | vigência a partir de 01/01/2027; prazo 20/12/2026 | bloqueia: "não pode ser antes de 01/01/2027" | `test_rn02_prazo_antes_do_inicio_da_vigencia_e_bloqueado` |
| CT-09 | RN-02 | Contrato vencido | vigência até 31/12/2025 | bloqueia: "Contrato vencido em 31/12/2025" | `test_rn02_contrato_vencido_nao_recebe_ordem` |
| CT-10 | RN-02 | "Hoje" no horário de Brasília | 02:30 de 05/12 em UTC | hoje = 04/12/2026 | `test_hoje_segue_o_horario_de_brasilia` |
| CT-11 | RN-03 | Reduzir o contrato abaixo do comprometido | R$ 200.000 comprometidos; novo total R$ 199.999,99 e R$ 200.000,00 | 199.999,99 bloqueia; 200.000,00 passa | `test_rn03_reducao_abaixo_do_comprometido_e_bloqueada` |
| CT-12 | RN-03 | Encurtar a vigência antes do maior prazo | maior prazo 20/12/2026; novo fim 19/12/2026 | bloqueia | `test_rn03_vigencia_antes_do_maior_prazo_e_bloqueada` |
| CT-13 | RN-03 | Edição pela tela | gestor reduz o total para R$ 59.999,99 com R$ 60.000 emitidos | nada é gravado; aviso na tela | `test_rn03_edicao_abaixo_do_comprometido_nao_grava` |
| CT-14 | RN-04 | O que cada papel vê | uma ordem em cada um dos 12 status; cada um dos 6 papéis abre Minhas pendências | cada papel vê exatamente os status em que tem ação | `test_rn04_pendencias_por_papel` |
| CT-15 | RN-04 | Ação da contratada | ordem "emitida" | aparece com o botão "Objeto entregue" | `test_rn04_contratada_ve_a_acao_objeto_entregue` |
| CT-16 | RN-04 | Contador do menu | ordens pendentes para o papel | "Minhas pendências (N)" com N igual ao total da tela | `test_rn04_menu_mostra_o_total_de_pendencias` |
| CT-17 | RN-04 | Visão do admin | admin abre a tela | título "Todas em aberto" | `test_rn04_admin_ve_todas_em_aberto` |
| CT-18 | RN-05 | Emitida com prazo ontem | status "emitida", prazo 03/12/2026, hoje 04/12/2026 | atrasada há 1 dia | `test_rn05_emitida_vencida_esta_atrasada` |
| CT-19 | RN-05 | Prazo hoje | status "emitida", prazo 04/12/2026 | ainda não está atrasada | `test_rn05_prazo_hoje_ainda_nao_esta_atrasada` |
| CT-20 | RN-05 | Já entregue | prazo ontem; status recebimento provisório, demanda de correção ou paga | não está atrasada | `test_rn05_entregue_nao_esta_atrasada` |
| CT-21 | RN-05 | Contador e filtro | 1 atrasada, 1 no prazo, 1 entregue vencida | painel mostra "Atrasadas 1"; "Só atrasadas" lista só a atrasada | `test_rn05_painel_conta_as_atrasadas`, `test_rn05_filtro_so_atrasadas` |
| CT-22 | RF-03 | Fluxo completo da esteira | ordem emitida; cada papel executa a sua etapa | chega a "paga" com 11 registros na trilha | `test_fluxo_completo_de_emitida_ate_paga` |
| CT-23 | RF-03 | Papel sem permissão | contratada tenta o recebimento provisório | aviso "Etapa inválida" e a ordem não muda | `test_papel_sem_permissao_recebe_aviso_e_a_ordem_nao_muda` |
| CT-24 | D04 | Valores inválidos | Infinity, sNaN, NaN, 1.234, 0, -5, 1e30 | recusado sem erro 500 | `test_d04_valor_invalido_e_recusado_sem_erro_500` |
| CT-25 | D06 | Número repetido | contrato CT-001/2026 já existe | aviso no formulário, sem erro 500 | `test_d06_contrato_com_numero_repetido_mostra_aviso` |
| CT-26 | D08 | Contratada fora de contratos e relatórios | contratada abre `/contracts`, `/reports` e o CSV | 403 nas três | `test_d08_contratada_nao_acessa_contratos_nem_relatorios` |
| CT-27 | D11 | Hora da trilha | etapa gravada às 02:30 UTC de 05/12 | mostra 04/12/2026 23:30 | `test_d11_trilha_da_ordem_mostra_o_horario_de_brasilia` |
| CT-28 | D16 | Fórmula no CSV | descrição "=1+1" | célula sai como '=1+1 | `test_d16_csv_neutraliza_formula_na_descricao` |
| CT-29 | RF-04 | Saúde | GET `/health` sem login | 200 com status ok; 503 se o banco cair | `test_health_responde_sem_login_e_mostra_a_versao`, `test_health_avisa_quando_o_banco_cai` |
| CT-30 | Demo | Roteiro da apresentação | dados do seed | cada passo da demo dá o resultado esperado | `test_roteiro_demo` |
| CT-31 | RF-03 | Etapas com a mesma hora | três etapas gravadas no mesmo instante | a trilha mostra da mais nova para a mais antiga, na ordem de registro | `test_trilha_fica_em_ordem_quando_duas_etapas_tem_a_mesma_hora` |

A lista completa, com todos os 95 testes ligados às regras e aos defeitos, está em [rastreabilidade.md](rastreabilidade.md).

## Referências

- SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Cap. 8 (Teste de software).
- POLO, Rodrigo Cantú. *Validação e teste de software*. Curitiba: Contentus, 2020. Casos de teste, valores-limite e regressão.
- FEATHERS, Michael C. *Working effectively with legacy code*. Upper Saddle River: Prentice Hall, 2004. Testes de caracterização.
