# Ficha 4 · Clínica de sustentação

**Ficha 4 de 10** · Tema: clínica de sustentação · Responsável: Vitor · Situação em 04/12/2026

*Sair de "funciona na minha máquina" para "outra equipe assume o sistema".*

Diagnóstico feito em 04/12/2026. O ☒ marca a situação da Release 2.0; a coluna "Evidência ou lacuna" diz também como o critério estava na base recebida (`v1.0.0`).

| Critério | Atende | Parcial | Não atende | Evidência ou lacuna |
| --- | :---: | :---: | :---: | --- |
| Clonar e executar sem apoio oral | ☒ | ☐ | ☐ | Na `v1.0.0`: parcial; o sistema não subia no Python 3.9 do macOS (D01) e não havia `.env.example`. Agora: `.python-version`, `.env.example`, comando de seed e passo a passo no README e no [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md). No teste de retomada de 04/12, a ferramenta de IA subiu o sistema num clone novo, seguindo só o README, em 14 segundos ([seção 9](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md#9-teste-de-retomada)). Ressalva: o teste não foi feito por outra equipe ([A10](../06-gerenciamento-do-projeto/A10-registro-de-mudancas.md), M08), então a evidência é mais fraca do que o Caderno pede. |
| Arquitetura e decisões documentadas | ☒ | ☐ | ☐ | Na `v1.0.0`: não atendia. Agora: [ADR-001 a ADR-003](../07-sustentacao-e-encerramento/02-adrs/) e diagramas em [Projeto do sistema](../03-projeto-do-sistema/). |
| Suíte automatizada verde | ☒ | ☐ | ☐ | Na `v1.0.0`: parcial; 3 testes, usando o banco de desenvolvimento (D02). Agora: 95 testes em banco de memória, com cobertura total de 93% (`app.py` 90%, `models.py` 100%). |
| Pipeline executado a cada push | ☒ | ☐ | ☐ | Na `v1.0.0`: não atendia. Agora: `.github/workflows/testes.yml` roda a cada push na `main` e a cada pull request. |
| Configuração separada do código | ☐ | ☒ | ☐ | Na `v1.0.0`: parcial. Agora: as variáveis vêm do `.env`, lido pelo `config.py`. Lacuna: ainda existem uma chave secreta padrão e senhas de demonstração no código (D22, aberto). |
| Release identificável e rastreável | ☒ | ☐ | ☐ | Na `v1.0.0`: não atendia. Agora: tags `v1.0.0`, `v2.0.0-rc1` e `v2.0.0`, `CHANGELOG.md`, notas da release e `/health` mostrando a versão. Cada mudança entrou por um PR; os PRs de funcionalidade e de defeito fecham ou citam a issue (`Closes #n` ou `Refs #n`). |
| Log e verificação de saúde | ☐ | ☒ | ☐ | Na `v1.0.0`: não atendia. Agora: rota `/health`, que confere o banco, e erros 500 registrados no log do terminal. Lacuna: o log não vai para arquivo nem para um serviço central. |
| Plano de manutenção e handover | ☒ | ☐ | ☐ | Na `v1.0.0`: não atendia. Agora: o [roteiro de retomada](../07-sustentacao-e-encerramento/03-roteiro-de-retomada.md) (rollback, riscos, quem sabe o quê), o [guia de Git](../04-ambiente-implementacao-e-versionamento/05-guia-git-passo-a-passo.md) e os defeitos restantes como issues abertas. |

**Risco de sustentação mais crítico:** a configuração insegura por padrão (D22). Quem publicar o sistema sem criar o `.env` roda com uma chave secreta conhecida, e a tela de login mostra as senhas de demonstração.

**Menor ação capaz de reduzir esse risco:** fora do modo de demonstração, o sistema se recusa a subir sem `SECRET_KEY` e esconde o quadro de credenciais da tela de login. O problema já está na issue #22; essa ação fica para a 2.1, como registrado no backlog e no CHANGELOG.

**Como a equipe provará a melhoria:** com dois testes automáticos. Um sobe o sistema sem `SECRET_KEY` fora do modo de demonstração e espera uma mensagem de erro clara; o outro abre a tela de login nesse modo e confere que não há senhas nela.

Referência: SOMMERVILLE (2018), cap. 9 — Evolução de software; cap. 25 — Gerenciamento de configuração.
