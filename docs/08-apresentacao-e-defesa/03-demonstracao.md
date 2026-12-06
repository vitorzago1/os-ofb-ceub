# Demonstração ao vivo

É o slide 11, com o Matheus, em uns 2 minutos. Mostra a F1, a F3 e a F2 funcionando com os dados de demonstração do dia.

## Preparação, no dia

- O jeito mais fácil é o atalho `Iniciar_demonstracao`, que fica na pasta da entrega (fora do repositório). Com dois cliques ele apaga o banco, cria os dados de hoje, sobe o sistema na porta 5000 (ou na 5001, se o AirPlay do Mac estiver usando a 5000) e abre o navegador.
- Sem o atalho: apague o `os_ofb.db`, rode `flask --app app seed` e depois `flask --app app run` (ou `--port 5001`). A instalação está no [README](../../README.md).
- Abra sempre `http://127.0.0.1:5000` (ou `:5001`), e só depois do `Running on` no terminal.
- Deixe duas janelas abertas: a normal com o usuário `gestor` e a anônima com o `fiscaltec`. As senhas aparecem na tela de login.

## Os cinco passos

1. Como gestor, abra Contratos: o CT-002/2026 vale R$ 100.000,00, tem R$ 95.000,00 comprometidos e R$ 5.000,00 de saldo (F1).
2. Em Nova OS/OFB, escolha o CT-002/2026 e tente R$ 6.000,00: aparece "Valor excede o saldo de R$ 5.000,00." e nada é gravado (F1).
3. Tente a mesma OS com R$ 1.000,00, mas com prazo depois do fim do contrato: a emissão também é bloqueada, agora pela vigência (F1).
4. Volte ao painel e clique no cartão Atrasadas, que mostra 1: a lista vem filtrada com a OS-2026-001, "Atrasada há 3 dias" (F3).
5. Na janela anônima, como fiscaltec, Minhas pendências mostra 2. Abra a OS-2026-002, escreva a evidência "Rede testada em todas as salas do bloco B." e registre Avaliação conforme: a ordem vai para o fiscal administrativo e o contador cai para 1 (F2).

A evidência precisa ter pelo menos 5 letras. O mesmo roteiro roda no teste `test_roteiro_demo` a cada pull request, então se ele está verde a demonstração funciona com os dados do seed.

## Plano B

Não tem vídeo de reserva (ele saiu do plano em 04/12). Se o sistema travar, o Matheus diz "vou mostrar pelas telas que a gente capturou", volta ao slide 10 e segue os mesmos passos pelas imagens. As capturas, com a explicação de cada uma, estão no [protótipo de interface](../03-projeto-do-sistema/07-prototipo-de-interface.md) e na pasta `docs/03-projeto-do-sistema/telas/`.
