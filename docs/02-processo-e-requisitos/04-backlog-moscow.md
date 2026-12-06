# Backlog priorizado com MoSCoW

O backlog junta as três histórias e os 22 defeitos achados no código do professor. A prioridade segue o MoSCoW (Must, Should, Could, Won't), como na [Ficha 7](../09-fichas-do-caderno/ficha-07-escopo-da-evolucao.md). No lugar do Trello, cada item é uma issue no GitHub com um rótulo de prioridade (`prio: must`, `prio: should`, `prio: could` ou `prio: won't`).

## Must (obrigatório)

- Saldo e vigência na emissão, F1 (#25)
- Minhas pendências, F2 (#26)
- Alerta de atraso, F3 (#27)
- Python 3.9 do macOS sem `scrypt` (#1)
- Testes rodando no banco de desenvolvimento (#2)
- Emissão sem saldo nem vigência, resolvido pela própria F1 (#3)
- Valor aceita Infinity, sNaN e 3 casas (#4)
- Edição de contrato sem validação (#5)
- Número repetido gera erro 500 (#6)
- Ambiente diferente em cada máquina (#7)
- Contratada vê, exporta e movimenta ordens de qualquer contrato (#8), feito em parte: ela não acessa mais Contratos, Relatórios e o CSV

## Should (importante)

- Hora em UTC nas telas (#11)
- Valores, status e CSV fora do padrão brasileiro (#12)
- Evidência só com espaços é aceita (#13)
- Erros crus em inglês (#14)
- Roteiro do README incompleto (#15)
- Fórmula no CSV (#16)
- Ordem sem prazo derruba a lista (#18)
- Rota `/health`, para saber se o sistema está no ar
- Ficaram para a 2.1: limite de login por IP (#9), auditoria que aceita o IP do cliente e não registra falhas (#10), chave secreta padrão e senhas de demonstração na tela de login (#22)

No GitHub, as issues #16 e #18 ainda estão com o rótulo `prio: could`.

## Could (desejável, ficou para a 2.1)

- Glosa com valor e cancelamento de OS/OFB
- Clique duplo em "Registrar etapa" grava duas vezes (#17)
- Busca trata `%` e `_` como curingas e não acha maiúsculas acentuadas (#19)
- Bootstrap do CDN sem verificação de integridade (#20)

## Won't (fora desta entrega, fica para a 3.0)

- Fiscais designados por contrato
- Anexos de evidência, termos de recebimento em PDF e avisos por e-mail
- Segregação de funções: hoje o admin pode fazer todos os passos (#21)
- O resto do #8: ligar a contratada só aos contratos dela
- Publicação na nuvem (fora do escopo, sem data)

## Como a gente usou a prioridade

O Must é o objetivo do Termo de Abertura: a v2.0.0 com F1, F2 e F3 e os defeitos #1 a #8 corrigidos. Se o trabalho atrasasse, a regra era cortar escopo, nunca a data. Nenhum Must foi cortado; só o #8 ficou em parte, porque o sistema não liga usuário a contrato.

Os Should entraram quando sobrou tempo da reserva, começando pelos que aparecem nas telas e no README. O limite de login (#9) e a auditoria das falhas (#10) não aparecem na demonstração, e as senhas na tela de login (#22) servem justamente para a demonstração em sala. Os Could são de baixa severidade. O README ainda lista duas limitações da esteira para a 2.1: depois da pendência documental, a ordem fica na fila do fiscal administrativo, embora quem precise agir seja a contratada; e a ordem em correção ainda não tem prazo próprio.
