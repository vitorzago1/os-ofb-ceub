# Pipeline

A cada execução do pipeline, o GitHub Actions prepara um ambiente limpo e roda os testes automaticamente. A configuração está no arquivo `.github/workflows/testes.yml`.

## Quando roda

- A cada pull request, e de novo a cada commit novo no PR.
- A cada push na `main`, ou seja, a cada merge.

## O que faz

1. Baixa o código e instala o Python 3.12, a versão do `.python-version`.
2. Instala as dependências do `requirements-dev.txt`.
3. Roda `pytest --cov`. Se algum teste falha, o check "testes" fica vermelho no PR.
4. Guarda o relatório de cobertura (`coverage.xml`) na página da execução.

O combinado do grupo é que nada entra na `main` com o check vermelho. Todas as execuções estão em [github.com/vitorzago1/os-ofb-ceub/actions](https://github.com/vitorzago1/os-ofb-ceub/actions).
