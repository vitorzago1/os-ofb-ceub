# Plano de testes

Este plano diz **o que** testamos na Release 2.0, **como** os testes foram pensados e **como rodar**. Os números da última execução estão em [03 · Testes automatizados e resultados](03-testes-automatizados-e-resultados.md) e em [04 · Cobertura](04-cobertura.md).

## Objetivo e escopo

- **Objetivo:** mostrar que as regras novas da 2.0 (RN-01 a RN-05), a esteira de fiscalização que já existia e os defeitos corrigidos funcionam, e avisar logo se uma mudança quebrar algo.
- **O que entra:** as regras de negócio de `services.py` e `workflow.py`, as rotas de `app.py` (login, formulário, banco e HTML da resposta), os validadores de `forms.py`, os dados de demonstração e o roteiro da apresentação.
- **O que fica de fora:** teste no navegador de verdade (os testes leem o HTML devolvido pelo Flask), teste de carga e as regras que ainda não existem, como a segregação de funções (D21).
- **Meta de cobertura:** pelo menos 70% em `app.py` e `models.py`, como está no objetivo do [A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md). O pipeline mede, mas não bloqueia abaixo da meta ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M02).
- **Quem responde:** o Vitor responde por testes, cobertura, pipeline e issues ([A06](../06-gerenciamento-do-projeto/A06-raci.md)). Os testes foram escritos com o Claude Code, pela conta do Vitor ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M03).

## Estratégia

Os testes seguem os níveis de Sommerville (2018, cap. 8) e as técnicas de projeto de casos de Polo (2020):

| Nível | O que testa | Exemplo |
| --- | --- | --- |
| Unidade | uma função de regra, sem banco e sem navegador, com data fixa (`HOJE = 04/12/2026`) | `test_rn01_valor_acima_do_saldo_e_bloqueado` |
| Integração | a rota inteira: login, formulário, banco e HTML da resposta, com o `test_client` do Flask | `test_rn01_emissao_acima_do_saldo_nao_grava_e_mostra_o_aviso` |
| Sistema (ponta a ponta) | o roteiro da apresentação, passo a passo, com os dados do seed | `test_roteiro_demo` |
| Regressão | o comportamento da v1.0.0, registrado antes de mexer no código | `tests/test_caracterizacao.py` |

Os testes de regressão são **testes de caracterização** (Feathers, 2004): primeiro foi registrado como a esteira já funcionava (PR #28) e só depois o `app.py` foi alterado. Se a refatoração mudasse algum comportamento, um desses testes ficaria vermelho.

| Técnica | Onde foi usada |
| --- | --- |
| Valores-limite | valor igual ao saldo e um centavo acima (RN-01); prazo hoje e ontem, prazo no fim e no dia seguinte (RN-02); comprometido exato e um centavo abaixo (RN-03); prazo hoje e ontem (RN-05) |
| Partição de equivalência | valores inválidos do D04 (infinito, NaN, 3 casas, zero, negativo, grande demais) contra o menor válido, R$ 0,01 |
| Tabela de decisão | matriz papel × status × ação: 6 papéis contra 12 status (`test_matriz_papel_status_acao`, `test_rn04_pendencias_por_papel`) |
| Teste de defeito | cada defeito ganhou um teste que falhava antes da correção e passa depois (`test_dXX_...`) |

Os casos de teste, com entrada e resultado esperado, estão em [02 · Casos de teste](02-casos-de-teste.md).

## Ambiente de teste

- Os testes usam um banco SQLite **em memória**, criado do zero em cada teste pela fixture `ambiente_isolado` (`tests/conftest.py`). Eles nunca tocam no `os_ofb.db`.
- Cada teste começa com os usuários de demonstração e sem bloqueio de login. A fixture `logar` abre um "navegador de teste" já logado com o usuário pedido.
- Os testes de regra usam uma data fixa como "hoje"; os de tela usam datas relativas a hoje, para não vencer com o calendário.
- Mesmas versões em todo lugar: Python 3.12 (`.python-version`) e pacotes com versão fixa em `requirements-dev.txt`.

## Como rodar

```bash
pip install -r requirements-dev.txt
pytest                      # todos os testes
pytest --cov                # com cobertura de linha e de ramo, por arquivo
pytest -k rn01              # os testes que têm o código da regra no nome
pytest tests/test_f3_atraso.py   # só um arquivo
```

A cobertura de ramo já vem ligada no `pyproject.toml` (`branch = true`), então `pytest --cov` e `pytest --cov --cov-branch` dão o mesmo resultado.

O GitHub Actions roda `pytest --cov` a cada push na `main` e a cada pull request, e guarda o relatório `coverage.xml` como artefato. Detalhes em [05 · Pipeline](05-pipeline.md).

## Quando a suíte está aprovada

- Todos os testes passam no pipeline (check `testes` verde).
- Nenhum PR entra na `main` sem o check verde ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M06). A única ressalva até agora foi o PR #29, juntado com a última execução ainda rodando (ela terminou verde); o caso está em [05 · Pipeline](05-pipeline.md).
- Todo defeito corrigido tem um teste com o código dele no nome, ou uma evidência registrada na [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md).

## Referências

- SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Cap. 8 (Teste de software).
- POLO, Rodrigo Cantú. *Validação e teste de software*. Curitiba: Contentus, 2020. Casos de teste, valores-limite e regressão.
- FEATHERS, Michael C. *Working effectively with legacy code*. Upper Saddle River: Prentice Hall, 2004. Testes de caracterização.
