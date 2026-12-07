# Matriz de rastreabilidade (Ficha 3)

Na matriz, dá para seguir cada história e cada regra até o código, o teste que confere se ela funciona e o PR que trouxe a mudança. Os testes rodam no GitHub Actions a cada pull request. A maioria leva a regra no nome (`test_rn01_...` é a regra do saldo), então `pytest -k rn01` roda só os testes dela.

| Requisito | Código | Testes | PR |
| --- | --- | --- | --- |
| F1: saldo do contrato (#25) | `services.py`: `saldo()`, `validar_emissao()` | `test_f1_saldo_vigencia.py`: `test_rn01_*` | #29 |
| F1: prazo dentro da vigência | `services.py`: `validar_emissao()`, `hoje_brasilia()` | `test_rn02_*`, `test_hoje_segue_o_horario_de_brasilia` | #29 |
| F1: edição do contrato | `services.py`: `validar_edicao_contrato()` | `test_rn03_*` | #29 |
| F2: Minhas pendências (#26) | `workflow.py`: `acoes_permitidas()`; `app.py`: `pendencias_do_papel()` | `test_f2_pendencias.py`: `test_rn04_*` | #30 |
| F3: alerta de atraso (#27) | `services.py`: `esta_atrasada()`, `dias_de_atraso()` | `test_f3_atraso.py`: `test_rn05_*` | #31 |
| Esteira de fiscalização (já existia) | `workflow.py`: `TRANSITIONS` | `test_caracterizacao.py`, `test_trilha_fica_em_ordem_*` | #28 e #32 |
| Login e senha com hash (já existia) | `app.py`: `@login_required`; `models.py`: `User.set_password()` | `test_app.py`, `test_senha_nao_fica_em_texto_puro` | v1.0.0 e #23 |
| Sistema no ar (`/health`) | `app.py`: rota `/health` | `test_ambiente.py`: `test_health_*` | #32 |
| Roteiro da demonstração | `dados_demo.py` | `test_roteiro_demo.py` | #31 |

As histórias completas, com os critérios de aceitação, estão em [histórias de usuário](../02-processo-e-requisitos/03-historias-de-usuario.md). Os defeitos corrigidos, cada um com o teste que prova a correção, estão no [registro de defeitos](../05-qualidade-e-testes/04-registro-de-defeitos.md).

O ajuste no limite de tentativas de login e a separação de funções ficaram para depois e seguem sem teste nesta entrega. Hoje o admin pode fazer todas as etapas, inclusive as da contratada. Cada teste aponta para uma linha da matriz ou para um defeito registrado. Quando alguém abrir um PR com regra nova, acrescenta a linha na matriz no mesmo PR.

Um exemplo desse caminho é a regra do saldo. A história da issue #25 explica o problema do gestor. Na matriz, a linha do F1 (saldo do contrato) aponta para a validação no código, para o teste que tenta emitir acima do saldo e para o PR #29, que trouxe a mudança. Assim dá para conferir a regra desde o pedido até o resultado.
