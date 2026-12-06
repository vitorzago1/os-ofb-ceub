# Ficha 3 · Matriz de rastreabilidade requisito-teste

Responsável: Gabriel. Preenchida em 04/12/2026.

Aqui ficam só os requisitos críticos. A matriz completa, com todos os testes e os defeitos tratados, está na [matriz de rastreabilidade](../01-jornada-evidenciada/02-matriz-de-rastreabilidade.md). Todos os testes abaixo rodam no pipeline a cada pull request e estão verdes na `main`.

| Requisito | Código relacionado | Teste automatizado | Evidência |
| --- | --- | --- | --- |
| Valor dentro do saldo (F1) | `services.py`: `validar_emissao()` | `test_rn01_*` | PR #29, issue #25 |
| Prazo dentro da vigência (F1) | `services.py`: `validar_emissao()` | `test_rn02_*` | PR #29, issue #25 |
| Edição do contrato (F1) | `services.py`: `validar_edicao_contrato()` | `test_rn03_*` | PR #29, issue #25 |
| Pendências por papel (F2) | `workflow.py`: `acoes_permitidas()` | `test_rn04_*` | PR #30, issue #26 |
| Alerta de atraso (F3) | `services.py`: `esta_atrasada()` | `test_rn05_*` | PR #31, issue #27 |
| Senha nunca em texto puro | `models.py`: `User.set_password()` | `test_senha_nao_fica_em_texto_puro` | PR #23 |
| Só entra quem fez login | `app.py`: `@login_required` | os 3 testes originais | já existia na `v1.0.0` |
| Esteira de fiscalização | `workflow.py`: `TRANSITIONS` | testes de caracterização | PR #28 |

- Requisito crítico ainda sem teste: a segregação de funções. Hoje o admin consegue fazer todos os passos, até os da contratada. Como não existe a regra, não existe o teste; os dois entram com o vínculo entre usuário e contrato, na 3.0.
- Teste que não aponta requisito identificado: nenhum. O `test_login_page`, que antes só conferia um texto da página, agora aponta o acesso com login.
- Correção de rastreabilidade e responsável: quem abre um PR com regra nova acrescenta a linha na matriz no mesmo PR. O Gabriel mantém a matriz e o Vitor confere se cada teste novo leva o código da regra no nome.
