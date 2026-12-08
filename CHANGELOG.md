# Changelog

Formato baseado no Keep a Changelog. As versões seguem o versionamento semântico.

## [Não lançado]

- Documentação reorganizada pelos oito critérios do Projeto Integrador e revisada até 05/12, com o BPMN refeito e os slides em PDF (PRs #37 a #43). O sistema funciona igual à 2.0.0.
- Corrigido: o teste da vigência passou a usar como prazo o dia seguinte ao fim do contrato, 01/01/2027 (PR #43).
- Issues já resolvidas na 2.0.0 que tinham ficado abertas foram fechadas à mão no GitHub, em 04/12, à noite (registrado no PR #40).
- Versão simples dos documentos e dos slides: textos mais curtos, menos tabelas e com a cara do grupo (PR #44).
- Revisão do grupo em 06/12: textos mais informais, slides sem a caixa sobre IA e sem os rodapés, e prints da instalação e dos testes na parte 4 (PR #45).
- Corrigido: o caminho crítico do A04 passa a incluir o bloco H (slides e A09 a A12), a frase das pendências no slide 3 fala do papel de cada pessoa e o Documento 08 diz onde ficam os slides no ZIP (PR #46).
- Revisão de autoria pedida pelo Gabriel: os trechos sobre IA foram revisados com base nos registros, e a Ficha 9 passa a creditar ao Gabriel também o merge do PR #33 (PR #47).
- Trechos sobre o uso de IA mais neutros: os documentos dizem o que foi feito em cada etapa, e o uso do Claude fica declarado numa frase só, a mesma do slide 4 (PR #48).
- Revisão do pacote pelo Felipe: a frase dos prints da parte 4 deixa claro que foi a mesma máquina, numa pasta nova, e o quadro Kanban fica sem item em Fazendo (PR #49).
- Plano B fora da demonstração: depois que o roteiro da demonstração ficou sem o Plano B (commit do Gabriel), ele saiu também das falas, dos riscos e do registro de mudanças, na M16 (PR #50).
- Word da entrega juntados pelo Felipe, com os acréscimos do Gabriel: as unidades U1 a U7 na linha do tempo, o esboço de referência das telas, como registrar a retomada por outra equipe e perguntas sobre as decisões do projeto. O roteiro dos slides ficou sem as orientações internas do grupo, e o uso de IA fica declarado no README (PR #51).
- Link do quadro Kanban no GitHub Projects no README, no índice da documentação e no quadro Kanban (PR #52).
- Registro da defesa de 07/12: os quatro apresentaram juntos e o professor deu o aceite. Os textos que falavam da defesa e do ensaio no futuro passam para o que aconteceu (linha do tempo, A01, A02, A04, A08, A09, A11, quadro Kanban, perguntas e respostas e Ficha 10), e a planilha do Kit e o PDF dos slides ficam iguais aos do envio no AVA (o PDF passa a ser o apresentado, sem o nome no canto dos slides).

## [2.0.0] - 2026-12-04

Mesmo código da 2.0.0-rc1. Muda só a documentação.

- No teste de retomada, o sistema subiu do zero em 14 segundos, em um clone novo e seguindo só o README. O teste com um colega de outra equipe ficou pendente (PR #36).
- O README passou a avisar para esperar o `Running on` antes de abrir o endereço no Mac, um achado desse teste (PR #36).

## [2.0.0-rc1] - 2026-12-04

Release 2.0 "Saldo, prazos e pendências", candidata a versão final.

### Adicionado

- Saldo e vigência: a emissão é bloqueada acima do saldo ou com prazo fora da vigência, e o contrato não pode ser editado para ficar abaixo do comprometido (PR #29).
- Minhas pendências: tela com as ordens que esperam uma ação do papel, com o total no menu (PR #30).
- Alerta de atraso: selo "Atrasada há N dias", contador no painel e filtro "Só atrasadas" (PR #31).
- Dados de demonstração com datas a partir de hoje (`flask --app app seed`) e um teste que roda o roteiro da apresentação (PR #31).
- Rota `/health`, que mostra se o sistema e o banco estão no ar (PR #32).
- Testes de caracterização da esteira, escritos antes de mexer no código (PR #28). No total, 95 testes e 93% de cobertura.
- Pipeline de testes no GitHub Actions e arquivos do ambiente: `.python-version`, `.gitignore`, `.env.example` e `requirements-dev.txt` (PR #23).
- Guia de Git do grupo (PR #24) e a documentação da release, com ADRs, roteiro de retomada, plano de gestão A01 a A12 e fichas (chegaram à `main` pelo PR #35).

### Alterado

- Regras de negócio separadas das rotas, em `workflow.py` e `services.py`, sem mudar o comportamento (PR #28).
- Status, papéis e ações aparecem por extenso nas telas (PR #32).
- Todas as dependências com versão fixa e o `config.py` lendo o `.env` (PR #23).
- O pipeline ficou só com a instalação, os testes e a cobertura; o ruff saiu dele (PR #24).
- O grupo passou a usar só a conta do GitHub do Vitor, e o merge na `main` só acontece com o pipeline verde (PR #35).

### Corrigido

- O sistema não subia no Python 3.9 do Mac: agora o projeto exige o Python 3.12, com as versões fixadas (PR #23).
- Os testes usavam o banco de desenvolvimento: agora usam um banco em memória, e o seed virou um comando (PR #23).
- Emissão acima do contrato ou fora da vigência, valores inválidos (Infinity, NaN, zero, mais de 2 casas), contrato com fim antes do início, número repetido dando erro 500 e evidência só com espaços (PR #29).
- A contratada não acessa mais Contratos, Relatórios nem o CSV (PR #30). O vínculo dela com os contratos fica para depois.
- Ordem sem prazo não derruba mais a lista (PR #31).
- Hora de Brasília na trilha, valores em reais no padrão brasileiro, CSV que abre em colunas no Excel e não vira fórmula, e telas de erro próprias (PRs #31 e #32).
- Roteiro de demonstração do README com todos os passos da esteira (PR #33).

### Em aberto

- Para a 2.1: limite de login, auditoria das falhas de login, clique duplo em "Registrar etapa", busca com `%` e acentos, integridade do Bootstrap e credenciais de demonstração.
- Para a 3.0: separação de funções e o vínculo da contratada com os contratos dela.

## [1.0.0] - 2026-12-01

- Código-base OS_OFB_CEUB entregue pelo professor, usado como linha de base.
