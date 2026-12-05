# Arquitetura do sistema

O OS/OFB é um **monólito em camadas**: um único programa Flask, que roda num processo só e guarda os dados num arquivo SQLite. Por dentro, o código está dividido em três camadas: apresentação, regras de negócio e dados (ADR-001). A novidade da Release 2.0 é a camada do meio: as regras de negócio saíram do `app.py` e foram para módulos que não conhecem o Flask e podem ser testados sem navegador (ADR-002).

```mermaid
flowchart TB
    usuario(["👤 Navegador"])
    subgraph apresentacao["Apresentação"]
        rotas["app.py<br/>rotas, login, papéis, telas de erro"]
        telas["templates/<br/>Jinja2 + Bootstrap"]
        formularios["forms.py<br/>validação dos campos"]
    end
    subgraph regras["Regras de negócio (sem Flask)"]
        workflow["workflow.py<br/>TRANSITIONS, acoes_permitidas,<br/>nomes por extenso"]
        services["services.py<br/>saldo, validar_emissao, esta_atrasada,<br/>hoje_brasilia, brl"]
    end
    subgraph dados["Dados"]
        models["models.py<br/>SQLAlchemy"]
        banco[("SQLite<br/>os_ofb.db")]
    end
    usuario <--> rotas
    rotas --> telas
    rotas --> formularios
    rotas --> workflow
    rotas --> services
    rotas --> models
    services -.-> models
    models --> banco
```

## O que cada camada faz

| Camada | Arquivos | Pode usar | Não pode usar | Testada por |
| --- | --- | --- | --- | --- |
| Apresentação | `app.py`, `templates/`, `forms.py` | regras e dados | (é a de cima) | testes de integração com o `test_client` |
| Regras de negócio | `workflow.py`, `services.py` | os objetos dos modelos, só para ler | Flask, `request`, sessão, HTML | testes de unidade com data fixa |
| Dados | `models.py` e o arquivo `os_ofb.db` | SQLAlchemy | regras e telas | os testes acima, com banco em memória |

- **Apresentação.** O `app.py` recebe o pedido do navegador, confere o login e o papel do usuário, chama o formulário do `forms.py` para validar os campos e devolve a tela montada a partir de `templates/`. Também ficam aqui as telas de erro e a rota `/health`.
- **Regras de negócio.** O `services.py` responde se uma OS/OFB pode ser emitida (saldo e vigência) e se uma ordem está atrasada. O `workflow.py` responde quem pode agir em cada status. As funções recebem tudo por parâmetro, inclusive a data de hoje, e devolvem a resposta; nenhuma delas importa o Flask.
- **Dados.** O `models.py` descreve as 5 tabelas com SQLAlchemy (ver o [modelo de dados](02-modelo-de-dados.md)). O banco é o arquivo `os_ofb.db`.

A linha tracejada entre `services.py` e `models.py` indica que o `services.py` não importa o `models.py`: ele recebe da rota um contrato ou uma ordem e só lê os campos. O `workflow.py` não usa nem isso, porque trabalha só com o status e o papel, que são textos.

Dois arquivos ficam fora do desenho: o `config.py`, que lê as configurações do `.env`, e o `dados_demo.py`, que cria o cenário da apresentação usando os modelos e o `TRANSITIONS`. A lista completa está na [estrutura do código](../04-ambiente-implementacao-e-versionamento/03-estrutura-do-codigo.md).

O que ainda não foi separado: as rotas ainda consultam os modelos diretamente para listar e gravar dados. O que saiu delas foi a decisão: se pode emitir, quem pode agir em cada status, se está atrasada.

## Onde cada funcionalidade fica

| Funcionalidade | Regra de negócio | Apresentação |
| --- | --- | --- |
| F1 · Saldo e vigência (RN-01, RN-02, RN-03) | `services.saldo()`, `validar_emissao()`, `validar_edicao_contrato()` | rotas `order_new` e `contract_edit`; colunas Comprometido e Saldo em `contracts.html` |
| F2 · Minhas pendências (RN-04) | `workflow.acoes_permitidas()` | `pendencias_do_papel()` e rota `/pendencias` no `app.py`; contador no menu (`base.html`) |
| F3 · Alerta de atraso (RN-05) | `services.esta_atrasada()`, `dias_de_atraso()`, `hoje_brasilia()` | cartão Atrasadas no painel, selo e filtro "Só atrasadas" na lista |

## Por que escolhemos essa arquitetura

As três decisões que mais pesam estão registradas em ADRs (registros de decisão de arquitetura, Ficha 6). Cada ADR traz o contexto, as alternativas descartadas e as consequências.

| ADR | Decisão | Alternativas descartadas | Motivo principal |
| --- | --- | --- | --- |
| [ADR-001](../07-sustentacao-e-encerramento/02-adrs/ADR-001-flask-sqlite-monolito-em-camadas.md) | Manter Flask + SQLite num monólito em três camadas | Django ou FastAPI; PostgreSQL; API separada do front-end | O projeto parte do código-base do professor e tinha seis dias: o objetivo era evoluir o sistema, não reescrevê-lo. O volume de dados é o de uma demonstração. |
| [ADR-002](../07-sustentacao-e-encerramento/02-adrs/ADR-002-regras-numa-camada-de-servico.md) | Tirar as regras do `app.py` e colocá-las no `workflow.py` e no `services.py`, sem Flask | Deixar as regras nas rotas; colocá-las como métodos dos modelos | A regra da esteira já estava repetida em duas rotas, e a F2 precisaria dela num terceiro lugar. Sem Flask, cada regra é testada sozinha, com data fixa. |
| [ADR-003](../07-sustentacao-e-encerramento/02-adrs/ADR-003-saldo-e-atraso-calculados-na-consulta.md) | Calcular saldo e atraso na hora da consulta, somando em `Decimal` | Coluna de saldo no contrato; soma no próprio SQL; rotina diária que marca os atrasos | Um saldo guardado pode ficar errado se uma rota esquecer de atualizá-lo. E o SQLite guarda valores em ponto flutuante: somar em `Decimal` não perde centavos. |

**Manter o que já funcionava (ADR-001).** Sommerville (2018, cap. 6) trata a arquitetura como um conjunto de decisões que afetam desempenho, segurança, disponibilidade e manutenibilidade. Num sistema pequeno e com prazo curto, o que mais pesa é a manutenibilidade, e a divisão em camadas ajuda nisso: dá para mudar uma camada sem reescrever as outras. O mesmo autor (cap. 9) lembra que evoluir um sistema que ainda atende costuma ser mais barato e menos arriscado do que trocá-lo. Na prática, o sistema sobe com `pip install` e um comando, e o banco é um arquivo.

**Separar as regras (ADR-002).** Pressman e Maxim (2021) tratam modularidade e separação por interesses como conceitos de projeto: um módulo com uma só responsabilidade é mais fácil de entender, testar e mudar. Com as regras fora das rotas, a regra da esteira fica num lugar só e é usada em três: na tela da ordem, na rota que registra a etapa e em Minhas pendências. Mexer em código que funciona é arriscado, então os testes de caracterização foram escritos antes da mudança, no PR #28 (Feathers, 2004). Eles passaram no `app.py` antigo (commit `337e77a`) e no novo (commit `31587ce`).

**Calcular em vez de guardar (ADR-003).** Guardar um valor que pode ser calculado cria redundância, e dado redundante pode ficar diferente da origem quando alguém esquece de atualizá-lo (Dennis, Wixom e Roth, 2014). Por isso a Release 2.0 não criou tabela nem coluna. Com o volume da demonstração, o cálculo leva milissegundos.

## Limites conhecidos

- O SQLite não serve para muitos usuários gravando ao mesmo tempo. Para uso real, a troca de banco fica para a 3.0 (ADR-001).
- O ADR-001 é a decisão mais difícil de reverter: trocar o banco ou o framework depois mexe em modelos, rotas e testes.
- A lista de contratos soma as ordens de cada contrato toda vez que é aberta. Com milhares de ordens, seria preciso otimizar a consulta (ADR-003).

## Como conferir

- `pytest tests/test_caracterizacao.py`: o fluxo de "Emitida" a "Paga", as três voltas da esteira e a matriz papel × status × ação continuam iguais depois da separação das regras.
- O relatório de cobertura do pipeline mostra 100% em `services.py` e `workflow.py`.

## Referências

- SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Cap. 6 (Projeto de arquitetura) e cap. 9 (Evolução de software).
- PRESSMAN, Roger S.; MAXIM, Bruce R. *Engenharia de software: uma abordagem profissional*. 9. ed. Porto Alegre: AMGH, 2021. Conceitos de projeto.
- DENNIS, Alan; WIXOM, Barbara Haley; ROTH, Roberta M. *Análise e projeto de sistemas*. 5. ed. Rio de Janeiro: LTC, 2014. Modelagem de dados e normalização.
- FEATHERS, Michael C. *Working effectively with legacy code*. Upper Saddle River: Prentice Hall, 2004. Testes de caracterização.
