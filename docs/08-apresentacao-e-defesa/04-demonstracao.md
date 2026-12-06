# Demonstração ao vivo

Slide 16, apresentado pelo Matheus, em cerca de 2 minutos e 20 segundos. A demonstração mostra as três melhorias funcionando com os dados de demonstração: F1 (saldo e vigência), F3 (alerta de atraso) e F2 (Minhas pendências). Se algo falhar, o Plano B é o último slide.

## 1. Preparação, no dia

No notebook da apresentação, com o projeto instalado como no [README](../../README.md) (Python 3.12, `.venv`, `pip install -r requirements.txt` e `.env`):

1. **Recriar o banco no dia.** O seed calcula as datas a partir do dia em que roda, e não recria o cenário se já houver ordens no banco. Por isso: pare o sistema, apague o arquivo `os_ofb.db` e rode:

   ```bash
   flask --app app seed
   ```

   O terminal mostra "Banco pronto: tabelas e dados de demonstração criados." O cenário criado tem o contrato CT-002/2026 com R$ 95.000,00 comprometidos e R$ 5.000,00 de saldo, uma OS atrasada há 3 dias e ordens em vários status ([roteiro de retomada, seção 4](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#4-banco-e-dados-iniciais)).

2. **Subir o sistema:**

   ```bash
   flask --app app run
   ```

   Espere aparecer `Running on http://127.0.0.1:5000` no terminal.

3. **Abrir sempre `http://127.0.0.1:5000`**, e não `localhost:5000`. No macOS, o Receptor AirPlay também usa a porta 5000 e responde 403 em `localhost` (e em `127.0.0.1`, enquanto o sistema ainda não subiu).

4. **Conferir a saúde:** `http://127.0.0.1:5000/health` deve responder `{"status": "ok", "banco": "ok", "versao": "2.0.0"}`.

5. **Abrir duas janelas do navegador:**

   | Janela | Usuário | Papel |
   | --- | --- | --- |
   | normal | `gestor` | Gestor do contrato |
   | anônima | `fiscaltec` | Fiscal técnico |

   As senhas de demonstração aparecem na tela de login.

6. **Opcional, antes de começar:** rodar o teste que executa o mesmo roteiro (seção 3). Se ele passa, a demonstração funciona com os dados do dia.

## 2. Os cinco passos

| Passo | Janela | O que fazer | Resultado esperado | Melhoria |
| --- | --- | --- | --- | --- |
| 1 | gestor | Abrir **Contratos**. | O CT-002/2026 vale R$ 100.000,00, tem R$ 95.000,00 comprometidos e R$ 5.000,00 de saldo. | F1 |
| 2 | gestor | Em **OS/OFB → Nova OS/OFB**, escolher o CT-002/2026 e tentar emitir uma OS de R$ 6.000,00. | A emissão é bloqueada com o aviso "Valor excede o saldo de R$ 5.000,00." e nada é gravado (RN-01). | F1 |
| 3 | gestor | Tentar a mesma OS com R$ 1.000,00, mas com prazo depois do fim do contrato. | A emissão é bloqueada com o aviso "O prazo passa do fim da vigência do contrato" (RN-02). | F1 |
| 4 | gestor | Voltar ao painel e clicar no cartão **Atrasadas**, que mostra 1. | A lista vem filtrada ("Só atrasadas") e mostra a OS-2026-001 com o selo "Atrasada há 3 dias": a contratada ainda não entregou (RN-05). | F3 |
| 5 | fiscaltec | Abrir **Minhas pendências**: o menu mostra 2. Abrir a OS-2026-002, escrever a evidência "Rede testada em todas as salas do bloco B." e registrar **Avaliação conforme**. | A ordem vai para o fiscal administrativo (Avaliação de aderência), sai da lista do fiscal técnico e o contador cai de 2 para 1 (RN-04). | F2 |

Cuidados:

- A evidência precisa ter pelo menos 5 letras; só espaços não contam (D13).
- O contrato CT-001/2026 vence em 31/12/2026. A demonstração usa o CT-002, que tem datas relativas ao dia do seed.

## 3. O teste que executa o mesmo roteiro

O teste `test_roteiro_demo`, no arquivo [`tests/test_roteiro_demo.py`](../../tests/test_roteiro_demo.py), cria os mesmos dados do seed e executa os cinco passos acima. Ele roda no pipeline a cada push na `main` e a cada pull request, então a demonstração é conferida a cada mudança no código. Entrou no PR #31.

Para rodar só ele:

```bash
pip install -r requirements-dev.txt
pytest tests/test_roteiro_demo.py
```

| Passo | O que o teste confere |
| --- | --- |
| 1 | a página de Contratos mostra CT-002/2026, R$ 95.000,00 e R$ 5.000,00 |
| 2 | a OS de R$ 6.000,00 recebe "Valor excede o saldo de R$ 5.000,00." |
| 3 | a OS de R$ 1.000,00 com prazo depois do fim recebe "passa do fim da vigência", e nenhuma das duas OS foi gravada |
| 4 | o painel mostra Atrasadas 1, e a lista filtrada mostra a OS-2026-001 "Atrasada há 3 dias" |
| 5 | depois da Avaliação conforme, a OS-2026-002 sai das pendências do fiscal técnico, o contador cai em 1, a ordem fica em Avaliação de aderência e aparece nas pendências do fiscal administrativo |

## 4. Plano B: se a demonstração falhar

O vídeo de reserva saiu do plano em 04/12 ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M09). A contingência do risco R2 ([A07](../06-gerenciamento-do-projeto/A07-riscos.md)) é o **slide 27 (Plano B)**, com 7 capturas da demonstração, e o sistema no notebook da apresentação, com os dados do dia.

Como usar:

1. Dizer: "Vou mostrar pelas telas que capturamos, com os mesmos dados." e ir para o slide 27.
2. Seguir os números das telas, que são os passos do slide 16, no mesmo tempo, cerca de 2 minutos. A fala está no [roteiro de apresentação](02-roteiro-de-apresentacao.md#slide-27--plano-b-da-demonstração--matheus-só-se-a-demonstração-falhar).
3. Ao terminar, voltar para o slide 17 (arquitetura) e seguir normalmente.

| Passo | Tela no slide 27 | Captura no repositório |
| --- | --- | --- |
| 1 | Saldo de R$ 5.000,00 | [02-contratos-saldo.jpg](../03-projeto-do-sistema/telas/02-contratos-saldo.jpg) |
| 2 | OS de R$ 6.000,00 recusada | [03-emissao-bloqueada.jpg](../03-projeto-do-sistema/telas/03-emissao-bloqueada.jpg) |
| 3 | sem tela: o aviso é igual ao da tela 2, com o motivo do prazo ("O prazo passa do fim da vigência do contrato") | — |
| 4 | Painel: 1 atrasada | [01-painel.jpg](../03-projeto-do-sistema/telas/01-painel.jpg) |
| 4 | Atrasada há 3 dias | [04-lista-com-atraso.jpg](../03-projeto-do-sistema/telas/04-lista-com-atraso.jpg) |
| 4 | Filtro "Só atrasadas" | [05-filtro-so-atrasadas.jpg](../03-projeto-do-sistema/telas/05-filtro-so-atrasadas.jpg) |
| 5 | Pendências do fiscal | [06-minhas-pendencias.jpg](../03-projeto-do-sistema/telas/06-minhas-pendencias.jpg) |
| 5 | Trilha da ordem | [07-trilha-da-ordem.jpg](../03-projeto-do-sistema/telas/07-trilha-da-ordem.jpg) |

A explicação de cada captura está nas [telas da Release 2.0](../03-projeto-do-sistema/07-prototipo-de-interface.md).
