# Guia de Git: passo a passo

Desde 04/12, todas as mudanças passaram pela conta do Vitor no GitHub, e quem fez cada passo do fluxo foi o Claude. Todo mundo do grupo precisa saber explicar o caminho de um PR. O passo a passo abaixo também serve para quem pegar o projeto depois.

## Para baixar e rodar

```bash
git clone https://github.com/vitorzago1/os-ofb-ceub.git
cd os-ofb-ceub
```

Depois é só seguir o "Como rodar" do [README](../../README.md).

## O caminho de uma mudança

1. Ir para a `main` e pegar a versão mais nova: `git switch main` e depois `git pull`.
2. Criar a branch da tarefa, por exemplo: `git switch -c vitor/alerta-atraso`.
3. Fazer a mudança no VS Code.
4. Rodar os testes: `pytest`.
5. Fazer o commit: `git add .` e depois `git commit -m "feat: mostra alerta de atraso na lista"`.
6. Mandar para o GitHub: `git push -u origin vitor/alerta-atraso`.
7. Abrir o PR no site do repositório (botão Compare & pull request e depois Create pull request), preencher as 3 linhas do modelo e esperar o check "testes" ficar verde.
8. Com o check verde, clicar em Merge pull request e depois em Confirm merge.

Na mensagem do commit, comece com `feat:` quando for algo novo e com `fix:` quando for uma correção. Dá para fazer vários commits na mesma branch: é só repetir os passos 5 e 6.

O combinado é simples: nada entra na `main` sem PR e sem o pipeline verde. Quando um PR é aberto em cima de outro (uma pilha), o merge vai de baixo para cima, começando pelo que aponta para a `main`. O que aconteceu quando isso não foi seguido está em [Git e GitHub](03-git-e-github.md).

## Deu erro, e agora?

- `rejected` ou `failed to push` no push: alguém mandou uma mudança antes. Rode `git pull origin main` e depois `git push` de novo.
- `CONFLICT` depois de um pull: abra o arquivo no VS Code e escolha qual versão fica (Accept Current, Accept Incoming ou Accept Both). Salve e rode `git add .`, `git commit -m "fix: resolve conflito"` e `git push`. Na dúvida, chame o grupo antes.
- Commit na `main` sem querer: antes do push, rode `git switch -c vitor/minha-tarefa`. O commit vai junto para a branch nova, e daí é seguir a partir do passo 6.
- X vermelho no PR: clique em Details, ao lado do X, e veja qual teste falhou. Rode `pytest` na sua máquina, corrija, faça o commit e o push de novo. O PR se atualiza sozinho.
