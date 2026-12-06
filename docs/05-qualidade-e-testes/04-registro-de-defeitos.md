# Registro de defeitos

Os 22 defeitos da versão 1.0.0 viraram as issues #1 a #22, abertas em 01/12 pela conta do Vitor. Em cada uma dá para ver o que acontecia, qual era o resultado esperado, como reproduzir o problema e qual era a gravidade.

O defeito do scrypt foi achado pelo Vitor no Ciclo 1, quando o sistema não subiu no Mac dele. Os outros apareceram na etapa de análise do código, que teve apoio da IA.

| Código | Issue | Defeito | Situação |
| --- | --- | --- | --- |
| D01 | [#1](https://github.com/vitorzago1/os-ofb-ceub/issues/1) | Sistema não sobe no Python 3.9 do Mac (scrypt) | corrigido |
| D02 | [#2](https://github.com/vitorzago1/os-ofb-ceub/issues/2) | Testes usavam o banco de desenvolvimento | corrigido |
| D03 | [#3](https://github.com/vitorzago1/os-ofb-ceub/issues/3) | Emissão sem conferir saldo e vigência | corrigido |
| D04 | [#4](https://github.com/vitorzago1/os-ofb-ceub/issues/4) | Valor aceitava Infinity, NaN e 3 casas | corrigido |
| D05 | [#5](https://github.com/vitorzago1/os-ofb-ceub/issues/5) | Edição de contrato sem validação | corrigido |
| D06 | [#6](https://github.com/vitorzago1/os-ofb-ceub/issues/6) | Número repetido dava erro 500 | corrigido |
| D07 | [#7](https://github.com/vitorzago1/os-ofb-ceub/issues/7) | Ambiente mudava conforme a máquina | corrigido |
| D08 | [#8](https://github.com/vitorzago1/os-ofb-ceub/issues/8) | Contratada vê ordens de qualquer contrato | em parte; resto na 3.0 |
| D09 | [#9](https://github.com/vitorzago1/os-ofb-ceub/issues/9) | Limite de login bloqueia o IP inteiro | aberto, 2.1 |
| D10 | [#10](https://github.com/vitorzago1/os-ofb-ceub/issues/10) | Auditoria não registra falhas de login | aberto, 2.1 |
| D11 | [#11](https://github.com/vitorzago1/os-ofb-ceub/issues/11) | Hora em UTC, e não a de Brasília | corrigido |
| D12 | [#12](https://github.com/vitorzago1/os-ofb-ceub/issues/12) | Valores e status fora do padrão brasileiro | corrigido |
| D13 | [#13](https://github.com/vitorzago1/os-ofb-ceub/issues/13) | Evidência aceitava só espaços | corrigido |
| D14 | [#14](https://github.com/vitorzago1/os-ofb-ceub/issues/14) | Tela de erro crua, em inglês | corrigido |
| D15 | [#15](https://github.com/vitorzago1/os-ofb-ceub/issues/15) | Roteiro do README incompleto | corrigido |
| D16 | [#16](https://github.com/vitorzago1/os-ofb-ceub/issues/16) | Texto com = vira fórmula no CSV | corrigido |
| D17 | [#17](https://github.com/vitorzago1/os-ofb-ceub/issues/17) | Clique duplo grava a etapa duas vezes | aberto, 2.1 |
| D18 | [#18](https://github.com/vitorzago1/os-ofb-ceub/issues/18) | Ordem sem prazo derrubava a lista | corrigido |
| D19 | [#19](https://github.com/vitorzago1/os-ofb-ceub/issues/19) | Busca com % e acentos | aberto, 2.1 |
| D20 | [#20](https://github.com/vitorzago1/os-ofb-ceub/issues/20) | Bootstrap sem verificação de integridade | aberto, 2.1 |
| D21 | [#21](https://github.com/vitorzago1/os-ofb-ceub/issues/21) | Sem separação de funções | aberto, 3.0 |
| D22 | [#22](https://github.com/vitorzago1/os-ofb-ceub/issues/22) | Chave e senhas de demonstração no código | aberto, 2.1 |

Dos 22 defeitos, 14 foram corrigidos e fechados. Sete ficaram abertos para depois. A correção da issue #8 cobriu só uma parte do problema, então ela também segue aberta.

Seis issues corrigidas (#11, #12, #14, #15, #16 e #18) não fecharam sozinhas, porque os PRs delas entraram em branches da pilha e não na `main`. Elas foram fechadas à mão em 04/12, à noite.

Para registrar um defeito novo, abra uma issue com o modelo "Defeito" (`.github/ISSUE_TEMPLATE/defeito.md`). Na correção, escreva primeiro o teste que mostra o problema e abra o PR com `Closes #N` na descrição.
