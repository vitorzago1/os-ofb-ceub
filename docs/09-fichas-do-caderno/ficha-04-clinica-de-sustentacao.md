# Ficha 4: clínica de sustentação

Sair de "funciona na minha máquina" para "outra equipe assume o sistema". Diagnóstico feito em 04/12/2026, comparando a base recebida (`v1.0.0`) com a Release 2.0.

Responsável: Vitor (qualidade, ambiente e release).

| Critério | v1.0.0 (antes) | Release 2.0 (agora) | Evidência ou lacuna |
| --- | --- | --- | --- |
| Clonar e executar sem apoio oral | Parcial | Atende | Antes: o sistema não subia no Python 3.9 do macOS (D01) e não havia `.env.example`. Agora: `.python-version`, `.env.example`, comando de seed e passo a passo no README e em `docs/retomada.md`. A prova com outra equipe é o teste de retomada de 05/12. |
| Arquitetura e decisões documentadas | Não atende | Atende | ADR-001 a ADR-003 em `docs/adr/` e diagramas em `docs/diagramas/`. |
| Suíte automatizada verde | Parcial | Atende | Antes: 3 testes, usando o banco de desenvolvimento (D02). Agora: 95 testes em banco de memória, cobertura total de 93% (`app.py` 90%, `models.py` 100%). |
| Pipeline executado a cada push | Não atende | Atende | `.github/workflows/testes.yml` roda a cada push e a cada pull request. |
| Configuração separada do código | Parcial | Parcial | Agora as variáveis vêm do `.env`, lido pelo `config.py`. Lacuna: ainda existem uma chave secreta padrão e senhas de demonstração no código (D22, aberto). |
| Release identificável e rastreável | Não atende | Atende | Tags `v1.0.0`, `v2.0.0-rc1` e `v2.0.0`, `CHANGELOG.md`, notas da release, e `/health` mostrando a versão. Cada mudança entrou por um PR ligado às issues. |
| Log e verificação de saúde | Não atende | Parcial | Agora: rota `/health`, que confere o banco, e erros 500 registrados no log do terminal. Lacuna: o log não vai para arquivo nem para um serviço central. |
| Plano de manutenção e handover | Não atende | Atende | `docs/retomada.md` (rollback, riscos, quem sabe o quê), `GUIA_GIT.md` e os defeitos restantes como issues abertas. |

**Risco de sustentação mais crítico:** a configuração insegura por padrão (D22). Quem publicar o sistema sem criar o `.env` roda com uma chave secreta conhecida, e a tela de login mostra as senhas de demonstração.

**Menor ação capaz de reduzir esse risco:** fora do modo de demonstração, o sistema se recusa a subir sem `SECRET_KEY` e esconde o quadro de credenciais da tela de login. Fica registrado na issue #22, para a 2.1.

**Como a equipe provará a melhoria:** dois testes automáticos: um sobe o sistema sem `SECRET_KEY` fora do modo de demonstração e espera uma mensagem de erro clara; o outro abre a tela de login nesse modo e confere que não há senhas nela.

Referência: SOMMERVILLE (2018), cap. 9 (Evolução de software) e cap. 25 (Gerenciamento de configuração).
