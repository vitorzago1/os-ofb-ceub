# Roteiro de retomada

O roteiro serve para quem for pegar o OS/OFB por conta própria. Ele mostra como rodar o sistema, como voltar para uma versão anterior, onde podem aparecer problemas e com quem falar.

## Como pegar o projeto

1. Clone o repositório e siga a instalação do [README](../../README.md) da raiz. Lá estão o Python 3.12 (o 3.9 do macOS não serve), o arquivo `.env`, o comando que cria os dados de demonstração e os testes.
2. Abra sempre `http://127.0.0.1:5000`, e só depois que o terminal mostrar `Running on`. No macOS, o AirPlay também usa a porta 5000; se ela estiver ocupada, suba com `--port 5001`.
3. Para saber se está tudo certo, abra `/health`: ele responde se o banco está ok e qual versão está rodando.
4. Para entender por que o sistema é do jeito que é, leia os três ADRs desta pasta. O que mudou em cada versão está no [CHANGELOG](../../CHANGELOG.md).

## Versões e como voltar (rollback)

- `v1.0.0` (01/12): o código do professor, sem mudanças.
- `v2.0.0-rc1` e `v2.0.0` (04/12): a Release 2.0. O código das duas é o mesmo; a rc1 virou a versão final depois do teste de retomada.

Se a versão nova der problema, é só voltar a tag (`git checkout v2.0.0-rc1` ou `git checkout v1.0.0`), reinstalar o `requirements.txt` e subir de novo. A 2.0 não criou tabela nem coluna, então o mesmo arquivo `os_ofb.db` funciona nas duas versões.

O backup é uma cópia do `os_ofb.db`, feita com o sistema parado. Se o banco estragar ou ficar cheio de dados de teste, apague o arquivo e rode o seed de novo.

Quem quiser conferir a entrega pode começar pela tag `v2.0.0`. Ela aponta para a versão usada na apresentação. Já a `main` também pode ter revisões feitas depois, como ajustes nos textos. A tag ajuda a equipe a voltar para a mesma versão sempre que precisar conferir um resultado.

## Riscos de manutenção

- Chave secreta padrão e senhas de demonstração na tela de login. Sempre crie o `.env` com uma `SECRET_KEY` própria e não use esses usuários fora da aula. A correção ficou para a 2.1.
- A contratada vê ordens de todos os contratos, porque o sistema não liga usuário a contrato. Fica para a 3.0.
- O admin consegue fazer todos os passos da esteira (não tem segregação de funções). Fica para a 3.0.
- O SQLite aguenta a disciplina, mas não muitos usuários gravando ao mesmo tempo.
- O fuso de Brasília está fixo em UTC−3. Se o horário de verão voltar, é preciso mudar `FUSO_BRASILIA` em `services.py`.
- Depois de "Pendência documental", a ordem continua na fila do fiscal administrativo, mas quem precisa agir é a contratada. Fica para a 2.1.
- O contrato de exemplo CT-001/2026 vence em 31/12/2026 e depois não aceita ordem nova. A demonstração usa o CT-002.

Os outros defeitos que ficaram abertos estão nas issues do GitHub.

## O teste de retomada (04/12)

O Caderno pede que um colega de outra equipe suba o sistema sozinho, só com a documentação. A verificação feita até aqui rodou em uma cópia nova do repositório, seguindo o README. A retomada por outra equipe ainda precisa ser confirmada. Essa troca está registrada no [registro de mudanças (A10)](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md).

Nesse teste, a `v2.0.0-rc1` foi clonada em uma pasta vazia de um Mac com Python 3.12 e com o cache do pip vazio. O teste seguiu só o README. O sistema subiu em 14 segundos, o `/health` respondeu ok, o roteiro da demonstração funcionou no navegador e a suíte de testes passou inteira. O único achado foi o 403 que aparece se você abrir o endereço antes do `Running on` (é o AirPlay respondendo), e o README passou a avisar. Como deu certo, a rc1 virou a `v2.0.0`.

Sendo honestos: isso mostra que o README basta para subir o sistema do zero, mas não mostra que uma pessoa de fora entende o projeto sem ajuda. Se der tempo até a defesa, a gente repete com um colega de outra equipe.

## Como registrar a retomada por outra equipe

O colega pode começar pelo README da versão 2.0.0 e usar uma cópia de demonstração. O combinado é seguir a documentação e anotar em qual passo precisou de ajuda.

A evidência deve mostrar a versão do Python e a tag usadas, a resposta da rota `/health` e o resultado de uma regra da demonstração. Por exemplo, a emissão de R$ 6.000,00 deve ser bloqueada no contrato com saldo de R$ 5.000,00.

Quando a verificação acontecer, o Vitor registra no [A11](../06-gerenciamento-do-projeto/A11-termo-de-aceite.md) a data, o ambiente, o resultado e o link das evidências. A confirmação por outra equipe segue pendente.

## Quem responde por cada parte

- Felipe: plano, cronograma, riscos e aceite.
- Gabriel: processo em BPMN, requisitos, rastreabilidade e diagramas.
- Matheus: as funcionalidades F1, F2 e F3 e a arquitetura (ADRs).
- Vitor: ambiente, testes, pipeline, issues e release.
