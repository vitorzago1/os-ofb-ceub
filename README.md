# OS/OFB · Release 2.0 "Saldo, prazos e pendências"

![Testes](https://github.com/vitorzago1/os-ofb-ceub/actions/workflows/testes.yml/badge.svg)

O OS/OFB é um sistema para acompanhar Ordens de Serviço ou de Fornecimento de Bens em contratos públicos. O gestor emite a ordem dentro de um contrato, a contratada entrega e os fiscais cuidam dos recebimentos, da avaliação, do faturamento e do pagamento, tudo com trilha de auditoria. A gente partiu do código OS_OFB_CEUB, usado em sala, e fez a versão 2.0 no Projeto Integrador de Engenharia de Software do CEUB (Ciência da Computação, Turma B, 2026/2, Prof. Uender Amaral). Grupo: Felipe Moura Franzo, Gabriel Guimarães de Souza, Matheus Santiago Valadares Fonseca e Vitor Zago Pontes Morais.

## O que tem de novo na 2.0

- Saldo e vigência: o sistema não deixa emitir ordem acima do saldo do contrato ou com prazo fora da vigência, e a lista de contratos mostra o comprometido e o saldo.
- Minhas pendências: cada papel vê numa tela só as ordens que esperam uma ação dele, com o total no menu.
- Alerta de atraso: ordem emitida com prazo vencido ganha o selo "Atrasada há N dias", e o painel conta as atrasadas.

## Como rodar

Precisa de Git e do Python 3.12. O Python 3.9 que vem no Mac não serve: falta o `scrypt` e o sistema não sobe. Para baixar o código, rode `git clone https://github.com/vitorzago1/os-ofb-ceub.git` e entre na pasta com `cd os-ofb-ceub`. Depois:

```powershell
# Windows (PowerShell)
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python app.py
```

```bash
# Linux ou macOS
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

O `python app.py` cria o banco com os dados de demonstração e sobe o sistema. Espere aparecer `Running on http://127.0.0.1:5000` e abra esse endereço. Dica para o Mac: use `127.0.0.1` e não `localhost`, porque o AirPlay também usa a porta 5000.

Se der erro:

- Erro de `scrypt` ao subir: o Python é o 3.9 do Mac. Instale o 3.12 e crie a `.venv` de novo.
- Erro 403 no navegador do Mac: é o AirPlay. Espere o `Running on` e use `127.0.0.1`, ou suba em outra porta com `flask --app app run --port 5001`.
- Banco bagunçado: pare o sistema, apague o `os_ofb.db`, rode `flask --app app seed` e suba de novo.

## Usuários de demonstração

As senhas aparecem na tela de login. Elas servem só para a demonstração em sala.

- `admin`: administrador
- `gestor`: gestor do contrato
- `fiscaltec`: fiscal técnico
- `fiscalreq`: fiscal requisitante
- `fiscaladm`: fiscal administrativo
- `contratada`: contratada

## Testes

```bash
pip install -r requirements-dev.txt
pytest --cov
```

Na [execução conferida no GitHub Actions](https://github.com/vitorzago1/os-ofb-ceub/actions/runs/47704096382), os 95 testes passaram e a cobertura ficou em 93%. A suíte roda automaticamente a cada PR.

## Limitações

- A contratada não acessa mais Contratos e Relatórios, mas ainda vê as ordens de todos os contratos, porque o sistema não liga usuário a contrato. Fica para a 3.0.
- O admin consegue fazer todos os passos da esteira, inclusive os da contratada. A separação de funções também fica para a 3.0.
- A chave secreta padrão está no código e as senhas aparecem no login. Fora da aula, use um `.env` com uma `SECRET_KEY` própria.
- O SQLite serve para a disciplina, mas não para muita gente gravando ao mesmo tempo.

## Documentação

- [Índice da documentação](docs/README.md), com cada item do checklist do professor e o arquivo que responde por ele
- [Quadro Kanban no GitHub Projects](https://github.com/users/Felipemourafranzo/projects/1), ligado às issues e aos PRs do repositório
- [Roteiro da demonstração](docs/08-apresentacao-e-defesa/03-demonstracao.md)
- [Guia de Git](docs/04-ambiente-implementacao-e-versionamento/04-guia-git-passo-a-passo.md)
- [Roteiro de retomada](docs/07-sustentacao-e-encerramento/01-roteiro-de-retomada.md), para quem for continuar o projeto
- [CHANGELOG](CHANGELOG.md), com o que mudou em cada versão

## Uso de IA

A gente usou o Claude como ferramenta de apoio no código, nos testes e nos textos. As mudanças feitas com esse apoio passaram pela conta do Vitor no GitHub, uma etapa por PR. O tema, as regras e as prioridades foram definidos pelo grupo.

- O grupo pediu as revisões de 05/12 e 06/12.
- O Vitor achou o defeito do `scrypt` no Ciclo 1, pediu cada etapa e autorizou cada publicação no GitHub, pela conta dele.
- O Matheus aprovou e juntou o PR #23 (03/12). O Gabriel juntou os PRs #30 a #34 (04/12), reescreveu os textos dos documentos e revisou a entrega com o Codex (06/12). O Felipe pediu os ajustes dos slides e revisou o pacote final (06/12).
