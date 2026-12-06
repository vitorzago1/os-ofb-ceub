# Ficha 6 · Registro de decisão de arquitetura (ADR)

Responsável: Matheus. Preenchida em 04/12/2026.

A ficha traz o ADR-001, porque é a decisão mais difícil de reverter das três. O texto completo está no [ADR-001](../07-sustentacao-e-encerramento/02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md); aqui fica o essencial.

- Título da decisão: manter Flask + SQLite num monólito em camadas.
- Status: aceita, em 01/12/2026.
- Contexto e problema: a gente tinha seis dias para evoluir o sistema do professor (Flask e SQLite num processo só), com volume de demonstração. Valia trocar de framework, de banco ou de arquitetura antes de fazer a F1, a F2 e a F3?
- Decisão tomada: manter as tecnologias e o monólito, em três camadas: apresentação (`app.py`, `templates/`, `forms.py`), regras de negócio (`workflow.py`, `services.py`) e dados (`models.py`).
- A gente considerou trocar para Django ou FastAPI, usar PostgreSQL ou separar a API do front-end. As três opções aumentariam o trabalho no meio do ciclo e não ajudariam a resolver o problema daquela entrega.
- Justificativa com autor, obra e capítulo: SOMMERVILLE, *Engenharia de software*, 10. ed., 2018, cap. 6 (camadas deixam mudar uma parte sem reescrever as outras) e cap. 9 (evoluir um sistema que atende é mais barato e menos arriscado que trocar).
- Consequências positivas: nenhuma migração, os testes originais continuam valendo e qualquer máquina com Python 3.12 sobe o sistema com um comando.
- Riscos e consequências negativas: o SQLite não serve para muitos usuários ao mesmo tempo, guarda dinheiro em ponto flutuante (por isso a soma em `Decimal`, no ADR-003) e trocar o banco depois mexe em modelos, rotas e testes.
- Como a decisão será verificada na prática: o pipeline instala tudo do zero em Python 3.12 e roda os testes em todo PR. O teste de retomada de 04/12, rodado com o Claude em um clone novo, subiu o sistema em 14 segundos. O teste com outra equipe ficou pendente.

As outras duas decisões estão no ADR-002 (regras numa camada de serviço, testável sem navegador) e no [ADR-003](../07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md) (saldo e atraso calculados na consulta, com soma em `Decimal`).
