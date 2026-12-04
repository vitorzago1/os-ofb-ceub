# Guia de Git do grupo

O jeito de trabalhar é um só: cada tarefa ganha uma branch, você commita nela, abre um pull request (PR), um colega aprova e **você mesmo** faz o merge.

**Vai só aprovar o PR de um colega?** Vá direto para [Como aprovar o PR de um colega](#como-aprovar-o-pr-de-um-colega). Quem revisa só aprova: nunca clica em **Merge pull request**.

## Uma vez só: preparar a máquina

```bash
git clone https://github.com/vitorzago1/os-ofb-ceub.git
cd os-ofb-ceub
```

Depois siga a seção de execução do [README.md](README.md) para criar a `.venv` e instalar as dependências.

Confira se o Git está com o seu nome e o e-mail da sua conta do GitHub. Sem isso, o commit não aparece como seu:

```bash
git config --global user.name "Seu Nome"
git config --global user.email "email-da-sua-conta-do-github@exemplo.com"
```

## Toda tarefa: os 8 passos

| # | O que fazer | Comando ou clique |
| --- | --- | --- |
| 1 | Ir para a `main` e pegar o que os outros fizeram | `git switch main` e depois `git pull` |
| 2 | Criar a branch da tarefa | `git switch -c seunome/o-que-vai-fazer`, por exemplo `git switch -c matheus/alerta-atraso` |
| 3 | Fazer a mudança no código | no VS Code |
| 4 | Conferir se os testes passam | `pytest` |
| 5 | Salvar a mudança num commit | `git add .` e depois `git commit -m "feat: mostra alerta de atraso na lista"` |
| 6 | Mandar para o GitHub | `git push -u origin seunome/o-que-vai-fazer` |
| 7 | Abrir o PR | no site do repositório, botão verde **Compare & pull request** e depois **Create pull request**. Preencha as 3 linhas do modelo. |
| 8 | Esperar a aprovação e fazer o merge (só o autor do PR) | quando aparecer "*fulano* approved these changes", clique em **Merge pull request** e depois em **Confirm merge** |

Na mensagem do commit, comece com `feat:` quando for algo novo e com `fix:` quando for correção. Pode fazer quantos commits quiser na mesma branch: repita os passos 5 e 6.

**Combinado do grupo:** só o autor do PR clica em Merge, e só depois da aprovação.

## Como aprovar o PR de um colega

1. Entre no github.com **pelo computador**. No celular, o botão não aparece. Se só tiver celular, ative **Versão para computador** no menu do navegador.
2. Abra o PR e clique na aba **Files changed**.
3. No canto direito, acima do código, clique no botão verde **Review changes** (em algumas telas, **Submit review**). Se não aparecer, diminua o zoom com Ctrl e a tecla menos (no Mac, Cmd e a tecla menos).
4. Escreva uma linha sobre o que você conferiu, marque **Approve** e clique em **Submit review**.
5. Na aba **Conversation**, confira se apareceu "approved these changes".

⚠️ **Não clique em Merge no PR dos outros.** Aprovar é o passo 4 acima, não o botão de merge.

## Deu erro, e agora?

| O que apareceu | O que fazer |
| --- | --- |
| `rejected` ou `failed to push` no `git push` | Alguém mexeu antes de você. Rode `git pull origin main`, depois `git push` de novo. |
| `CONFLICT` depois de um `git pull` | Abra o arquivo no VS Code, escolha qual versão fica (*Accept Current*, *Accept Incoming* ou *Accept Both*), salve e rode `git add .`, `git commit -m "fix: resolve conflito"` e `git push`. Na dúvida, chame o grupo antes. |
| Commitei na `main` sem querer | Antes de dar push, rode `git switch -c seunome/minha-tarefa`. O commit vai junto para a branch nova. Depois siga do passo 6. |
| X vermelho no PR (pipeline falhou) | Clique em **Details** ao lado do X e veja qual teste falhou. Rode `pytest` na sua máquina, corrija, commite e dê push de novo. O PR atualiza sozinho. |
