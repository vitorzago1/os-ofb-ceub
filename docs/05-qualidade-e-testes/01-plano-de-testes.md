# Plano de testes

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

## Referências

- SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Cap. 8 (Teste de software).
- POLO, Rodrigo Cantú. *Validação e teste de software*. Curitiba: Contentus, 2020. Casos de teste, valores-limite e regressão.
- FEATHERS, Michael C. *Working effectively with legacy code*. Upper Saddle River: Prentice Hall, 2004. Testes de caracterização.
