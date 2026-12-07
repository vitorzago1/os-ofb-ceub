# Testes automatizados

Os testes ficam na pasta `tests/` e rodam com o pytest. Eles usam um banco em memória, criado do zero em cada teste, e não mexem no `os_ofb.db`.

Os casos verificam as regras definidas pelo grupo. Os resultados de cada execução automática ficam na aba Actions do GitHub.

## Como rodar

```bash
pip install -r requirements-dev.txt
pytest --cov
```

## Resultado

A execução automática está disponível no [GitHub Actions](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47704096382), com o teste da demonstração e o relatório de cobertura.

Na execução conferida no GitHub Actions, os 95 testes passaram e a cobertura ficou em 93%. O relatório conta também os caminhos de cada condição. Por arquivo:

- `app.py`: 90%
- `config.py`: 100%
- `dados_demo.py`: 95%
- `forms.py`: 96%
- `models.py`: 100%
- `services.py`: 100% (as regras novas)
- `workflow.py`: 100% (a esteira)

A meta era 70% no `app.py` e no `models.py`, então ficou acima. O pipeline mede a cobertura em toda execução, mas não reprova se ela cair.

## Os arquivos de teste

- `test_ambiente.py`: o Python certo, a senha guardada com hash, o banco em memória e a rota `/health`.
- `test_app.py`: os 3 testes que já vinham no código do professor.
- `test_caracterizacao.py`: a esteira como funcionava antes da refatoração.
- `test_defeitos.py`: os defeitos corrigidos; cada teste falhava antes da correção.
- `test_f1_saldo_vigencia.py`, `test_f2_pendencias.py` e `test_f3_atraso.py`: as três novidades da 2.0.
- `test_roteiro_demo.py`: o roteiro da demonstração inteiro.

## O que os testes não pegam

- Eles não abrem um navegador de verdade; leem o HTML que o Flask devolve.
- Algumas partes do `app.py` ficaram sem teste: login com senha errada, o bloqueio depois de 5 tentativas, sair do sistema, a busca e a tela de auditoria.
- A separação de funções ainda não existe no sistema, então não tem teste.
