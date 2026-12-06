# Cobertura

Cobertura diz quanto do código os testes executaram. O relatório mede duas coisas:

- **Linha:** cada linha de código rodou pelo menos uma vez?
- **Ramo:** cada `if` foi pelos dois caminhos, o do "sim" e o do "não"?

## Como é medida

O `pytest-cov` mede a cobertura com a configuração do `pyproject.toml`:

| Opção | O que faz |
| --- | --- |
| `branch = true` | mede linha **e** ramo |
| `source = ["."]` | mede os arquivos do projeto |
| `omit = ["tests/*"]` | não conta os próprios testes |
| `show_missing = true` | mostra as linhas que não rodaram |
| `skip_empty = true` | esconde arquivos vazios |

## Resultado de 04/12/2026

Comando: `pytest --cov --cov-branch`, rodado em 04/12/2026, às 23:04 (horário de Brasília), na máquina local. Os 95 testes passaram. As colunas de linha e de ramo separadas foram calculadas com `coverage json` sobre a mesma execução.

Na revisão final, em 05/12/2026, às 19:20, rodamos de novo `pytest --cov` na máquina local, com a `main` no merge do PR #42 (`b236041`): 95 passaram em 46,94 s e a tabela de cobertura saiu igual, linha por linha (mesmas 517 linhas, 29 sem teste, 90 ramos, 12 parciais, 93%). Às 19:51, depois de corrigir a data de um teste da RN-02 na branch `vitor/revisao-final`, rodamos `pytest --cov --cov-branch` mais uma vez: 95 passaram em 45,25 s, com a mesma tabela.

| Arquivo | Linhas | Linhas sem teste | Ramos | Ramos parciais | Cobertura de linha | Cobertura de ramo | **Cobertura (linha e ramo)** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `app.py` | 298 | 27 | 56 | 10 | 90,9% | 82,1% (46 de 56) | **90%** |
| `config.py` | 14 | 0 | 0 | 0 | 100% | sem ramos | **100%** |
| `dados_demo.py` | 29 | 1 | 8 | 1 | 96,6% | 87,5% (7 de 8) | **95%** |
| `forms.py` | 45 | 1 | 12 | 1 | 97,8% | 91,7% (11 de 12) | **96%** |
| `models.py` | 66 | 0 | 0 | 0 | 100% | sem ramos | **100%** |
| `services.py` | 50 | 0 | 14 | 0 | 100% | 100% (14 de 14) | **100%** |
| `workflow.py` | 15 | 0 | 0 | 0 | 100% | sem ramos | **100%** |
| **Total** | **517** | **29** | **90** | **12** | **94,4%** | **86,7% (78 de 90)** | **93%** |

Como ler:

- **Ramo parcial** é um `if` que só foi por um dos caminhos.
- A coluna em negrito é a que o `pytest --cov` mostra. Ela junta linhas e ramos: (488 linhas cobertas + 78 ramos cobertos) ÷ (517 linhas + 90 ramos) = 566 ÷ 607 = 93%.
- **Meta:** pelo menos 70% em `app.py` e `models.py` ([A01](../06-gerenciamento-do-projeto/A01-termo-de-abertura.md)). Ficou em 90% e 100%: **meta cumprida**.
- O pipeline da `main` deu os mesmos números (execução [47463462247](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47463462247), 04/12/2026, 22:46): `app.py` com 298 linhas, 27 sem teste, 56 ramos, 10 parciais, 90%; total de 93%. A última execução da `main` até agora ([47475988493](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47475988493), merge do PR #42, 05/12/2026, 00:56) mostra a mesma tabela.

## O que ficou sem cobertura

São 29 linhas e 12 ramos. Em palavras simples:

| Arquivo e linhas | O que é | Por que não rodou |
| --- | --- | --- |
| `app.py` 158 e 452 | bloqueio do login depois de 5 tentativas erradas em 5 minutos (erro 429) e a página desse erro | nenhum teste erra a senha 5 vezes. Ligado ao D09 (#9), ainda aberto |
| `app.py` 167-168 | login com senha errada: guarda a tentativa e mostra "Credenciais inválidas." | todo teste entra com a senha certa |
| `app.py` 175-178 | sair do sistema (logout) | nenhum teste clica em "Sair" |
| `app.py` 214→226 e 218-225 | abrir o formulário de contrato novo e cadastrar um contrato com sucesso pela tela | a tela de cadastro só é testada no caso do número repetido (D06) |
| `app.py` 239 | editar um contrato colocando o número de outro contrato | o D06 só é testado no cadastro de contrato e de OS, não na edição |
| `app.py` 258 e 262 | busca de ordens pelo texto e filtro por status | os testes da lista não usam a busca nem o filtro por status. A busca tem o D19 (#19) aberto |
| `app.py` 301-302 | tentar emitir OS sem nenhum contrato cadastrado | os testes sempre têm contrato |
| `app.py` 364 | ação fora da lista permitida dá erro 403 | é uma proteção extra: o formulário já recusa antes ("Etapa inválida"), então na prática essa linha não é alcançada |
| `app.py` 433 | tela de Auditoria (`/audit`) | nenhum teste abre essa tela |
| `app.py` 447 | página de erro 404 (registro não encontrado) | nenhum teste pede um endereço que não existe |
| `app.py` 529-531 | bloco `if __name__ == "__main__"`, que só roda com `python app.py` | os testes importam o `app`, não o executam |
| `dados_demo.py` 52 | o seed de demonstração não mexe em nada se já existem ordens | nenhum teste chama o seed de demonstração com ordens já gravadas |
| `forms.py` 25 | valor que nem é número (ex.: "abc") | os testes do D04 usam valores que o Python ainda lê como número (Infinity, NaN, 1e30) |

Nada disso é regra nova da 2.0: `services.py` (RN-01 a RN-05) e `workflow.py` (esteira) estão com 100%. Os próximos testes que mais ajudariam são os de login errado e bloqueio, que entram junto com a correção do D09.

## O pipeline mede a cada execução

O GitHub Actions roda `pytest --cov --cov-report=term-missing --cov-report=xml` a cada push na `main` e a cada pull request. A tabela de cobertura aparece no log do passo "Testes com cobertura", e o arquivo `coverage.xml` fica guardado como artefato **cobertura** da execução. O pipeline não reprova por cobertura baixa: a meta de 70% fica fora dele ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M02). Detalhes em [05 · Pipeline](05-pipeline.md).
