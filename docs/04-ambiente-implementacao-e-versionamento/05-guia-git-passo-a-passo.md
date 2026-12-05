# Guia de Git do grupo

Desde 04/12 o grupo usa só a conta do GitHub do Vitor ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M06). As mudanças são feitas pelo Vitor, com a ferramenta de IA, e os outros integrantes não precisam mexer no Git. Este guia mostra o caminho que toda mudança faz, para qualquer um saber explicar na arguição e para quem for retomar o projeto.

## Para rodar o projeto na sua máquina

```bash
git clone https://github.com/vitorzago1/os-ofb-ceub.git
cd os-ofb-ceub
```

Depois siga a seção de execução do [README.md](../../README.md) para criar a `.venv` e instalar as dependências.

## O caminho de uma mudança: 8 passos

| # | O que fazer | Comando ou clique |
| --- | --- | --- |
| 1 | Ir para a `main` e pegar a versão mais nova | `git switch main` e depois `git pull` |
| 2 | Criar a branch da tarefa | `git switch -c vitor/o-que-vai-fazer`, por exemplo `git switch -c vitor/alerta-atraso` |
| 3 | Fazer a mudança no código | no VS Code |
| 4 | Conferir se os testes passam | `pytest` |
| 5 | Salvar a mudança num commit | `git add .` e depois `git commit -m "feat: mostra alerta de atraso na lista"` |
| 6 | Mandar para o GitHub | `git push -u origin vitor/o-que-vai-fazer` |
| 7 | Abrir o PR e esperar o pipeline | no site do repositório, botão verde **Compare & pull request** e depois **Create pull request**. Preencha as 3 linhas do modelo e espere o check **testes** ficar verde. |
| 8 | Fazer o merge | com o check verde, clique em **Merge pull request** e depois em **Confirm merge** |

Na mensagem do commit, comece com `feat:` quando for algo novo e com `fix:` quando for correção. Pode fazer quantos commits quiser na mesma branch: repita os passos 5 e 6.

**Combinado do grupo:** nada entra na `main` sem PR e sem o pipeline verde. Como a conta é uma só, o GitHub não deixa o autor aprovar o próprio PR; por isso a aprovação de outro integrante saiu da definição de pronto (M06). Quando um PR é aberto em cima de outro (uma pilha), o merge vai de baixo para cima: primeiro o PR que aponta para a `main`. A lição [L1](../06-gerenciamento-do-projeto/A12-licoes-aprendidas.md) conta o que aconteceu quando isso não foi seguido.

## Deu erro, e agora?

| O que apareceu | O que fazer |
| --- | --- |
| `rejected` ou `failed to push` no `git push` | Alguém mexeu antes de você. Rode `git pull origin main`, depois `git push` de novo. |
| `CONFLICT` depois de um `git pull` | Abra o arquivo no VS Code, escolha qual versão fica (*Accept Current*, *Accept Incoming* ou *Accept Both*), salve e rode `git add .`, `git commit -m "fix: resolve conflito"` e `git push`. Na dúvida, chame o grupo antes. |
| Commitei na `main` sem querer | Antes de dar push, rode `git switch -c vitor/minha-tarefa`. O commit vai junto para a branch nova. Depois siga do passo 6. |
| X vermelho no PR (pipeline falhou) | Clique em **Details** ao lado do X e veja qual teste falhou. Rode `pytest` na sua máquina, corrija, commite e dê push de novo. O PR atualiza sozinho. |
