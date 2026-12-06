# ADR-003: saldo e atraso calculados na consulta, com soma em Decimal

- **Status:** aceita
- **Data:** 02/12/2026
- **Ficha:** 6 (registro de decisão de arquitetura)

## Contexto e problema

A F1 precisa saber o saldo de cada contrato: o valor total menos o que já foi emitido. A F3 precisa saber se uma ordem está atrasada. Há dois jeitos de ter esses números: guardar no banco (uma coluna `saldo` no contrato, uma coluna `atrasada` na ordem) ou calcular na hora em que a tela é aberta.

Há um detalhe do SQLite: ele não tem um tipo decimal de verdade e guarda os valores como número de ponto flutuante. Somar muitos valores com centavos em ponto flutuante pode dar diferenças como R$ 0,01 a mais ou a menos.

## Decisão

- **Saldo** = valor total do contrato − soma das OS/OFB emitidas nele, calculado em `services.saldo(contrato)` toda vez que é preciso. Cada valor é convertido para `Decimal` com 2 casas antes da soma (`services.dinheiro`).
- **Atraso** = a ordem está "emitida" e a data de hoje, no horário de Brasília, passou do prazo (`services.esta_atrasada(ordem, hoje)`).
- Nenhuma coluna nova e nenhuma migração de banco.

## Alternativas analisadas

1. **Coluna `saldo` no contrato, atualizada a cada emissão.** Descartada: toda rota que mexe em ordem ou contrato teria de lembrar de atualizá-la. Se uma esquecer, o saldo fica errado e ninguém percebe. Também exigiria migração do banco.
2. **Somar no próprio SQL (`SUM`).** Descartada: o SQLite somaria em ponto flutuante.
3. **Rotina diária que marca as ordens atrasadas.** Descartada: dependeria de um agendador rodando e poderia ficar até um dia desatualizada.

## Justificativa

Guardar um dado que pode ser calculado a partir de outros cria redundância, e um dado redundante pode ficar diferente da origem quando alguém esquece de atualizá-lo. É o problema que a normalização evita na modelagem de dados (Dennis, Wixom e Roth, 2014, cap. 6, Modelagem de dados). Com o volume da demonstração, calcular na hora custa milissegundos. A escolha também segue a camada de serviço do ADR-002 (Sommerville, 2018, cap. 6, Projeto de arquitetura): a regra vira uma função pura, fácil de testar com datas e valores fixos.

## Consequências positivas

- O saldo nunca fica desatualizado, porque não existe cópia dele.
- Centavos exatos: o teste `test_rn01_saldo_soma_centavos_sem_erro_de_arredondamento` soma valores com centavos e confere o resultado.
- O atraso é recalculado a cada tela. Não depende de rotina agendada.

## Riscos e consequências negativas

- A lista de contratos soma as ordens de cada contrato toda vez que é aberta. Com milhares de ordens, seria preciso otimizar a consulta ou usar um banco com tipo decimal (3.0).
- Ordem sem prazo nunca conta como atrasada. É o comportamento correto, mas precisa estar escrito (README, limitações).
- **Exceção que ficou no código:** dois totais só de exibição ainda somam no SQL, com `func.sum(ServiceOrder.value)`: o cartão "Valor emitido" do painel (`app.py`, rota `dashboard`) e a coluna Valor dos Relatórios (`app.py`, rota `reports`). Eles não decidem nada: nenhuma regra de emissão usa esses números, e o saldo da RN-01 continua vindo de `services.saldo`, em `Decimal`. Na tela, os dois passam pelo filtro `brl`, que converte para `Decimal` e arredonda para 2 casas antes de mostrar. Percebemos essa diferença entre o ADR e o código na revisão final (05/12/2026); trocar essas duas somas por uma soma em `Decimal` é uma melhoria simples para uma próxima versão, ainda sem issue aberta.

## Como a decisão é verificada

- Testes da RN-01 com limites exatos: valor igual ao saldo passa, um centavo acima bloqueia.
- Testes da RN-05 com data fixa e `test_hoje_segue_o_horario_de_brasilia`: às 23:30 de Brasília ainda é o mesmo dia, embora em UTC já seja o seguinte.

## Referências

- DENNIS, Alan; WIXOM, Barbara Haley; ROTH, Roberta M. *Análise e projeto de sistemas*. 5. ed. Rio de Janeiro: LTC, 2014. Modelagem de dados e normalização.
- SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson Education do Brasil, 2018. Cap. 6 (Projeto de arquitetura).
