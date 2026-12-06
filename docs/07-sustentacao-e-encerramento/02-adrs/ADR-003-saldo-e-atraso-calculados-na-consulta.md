# ADR-003: saldo e atraso calculados na consulta, com soma em Decimal

Aceita em 02/12/2026.

## Contexto

A F1 precisa saber o saldo de cada contrato: o valor total menos o que já foi emitido. A F3 precisa saber se uma ordem está atrasada. Dá para guardar esses números no banco (uma coluna `saldo` no contrato, uma coluna `atrasada` na ordem) ou calcular na hora em que a tela abre.

Tem um detalhe do SQLite: ele não tem um tipo decimal de verdade e guarda os valores como ponto flutuante. Somar muitos valores com centavos assim pode dar diferença de um centavo para mais ou para menos.

## Decisão

- O saldo é o valor total do contrato menos a soma das OS/OFB emitidas nele, calculado em `services.saldo(contrato)` toda vez que precisa. Cada valor vira `Decimal` com 2 casas antes da soma.
- A ordem está atrasada quando ainda está "emitida" e a data de hoje, no horário de Brasília, já passou do prazo.
- Nenhuma coluna nova e nenhuma migração de banco.

Se a gente gravar um valor que já dá para calcular com os dados do banco, terá dois lugares para manter em dia. Se alguém esquecer de atualizar um deles, os valores podem divergir. É o tipo de problema que a normalização evita, como explicam Dennis, Wixom e Roth em Análise e projeto de sistemas (2014). Para o volume da demonstração, a conta leva milissegundos. Ela também fica numa função simples da camada de serviço do ADR-002, fácil de testar com datas e valores fixos, como na divisão em camadas descrita por Sommerville (2018, cap. 6).

## Alternativas

1. Coluna `saldo` no contrato, atualizada a cada emissão. Descartada: toda rota que mexe em ordem ou contrato teria de lembrar de atualizar. Se uma esquecer, o saldo fica errado e ninguém percebe. Também precisaria migrar o banco.
2. Somar no próprio SQL (`SUM`). Descartada: o SQLite somaria em ponto flutuante.
3. Uma rotina diária que marca as ordens atrasadas. Descartada: dependeria de um agendador rodando e poderia ficar até um dia desatualizada.

## Consequências

Pontos bons:

- O saldo nunca fica desatualizado, porque não existe cópia dele.
- Os centavos fecham: tem um teste que soma valores com centavos e confere o resultado, e outro que confere o limite exato (valor igual ao saldo passa, um centavo a mais bloqueia).
- O atraso é recalculado a cada tela, sem rotina agendada.

Pontos de atenção:

- A lista de contratos soma as ordens de cada contrato toda vez que abre. Com milhares de ordens, seria preciso otimizar a consulta ou usar um banco com tipo decimal (3.0).
- Ordem sem prazo nunca conta como atrasada. Está certo, mas precisa estar escrito, e está no README.
- Ficou uma exceção no código: dois totais só de exibição ainda somam no SQL, o cartão "Valor emitido" do painel e a coluna Valor dos Relatórios. Eles não decidem nada (o bloqueio da emissão usa `services.saldo`) e passam pelo filtro que arredonda para 2 casas antes de mostrar. Isso apareceu na revisão final de 05/12. Trocar essas duas somas por uma soma em `Decimal` é uma melhoria simples para a próxima versão, ainda sem issue aberta.

## Referências

DENNIS, Alan; WIXOM, Barbara Haley; ROTH, Roberta M. *Análise e projeto de sistemas*. 5. ed. Rio de Janeiro: LTC, 2014. Modelagem de dados e normalização.

SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Cap. 6 (Projeto de arquitetura).
