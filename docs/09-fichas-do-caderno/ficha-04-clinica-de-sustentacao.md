# Ficha 4 · Clínica de sustentação

Responsável: Vitor. Diagnóstico de 04/12/2026, comparando a Release 2.0 com a base que a gente recebeu (`v1.0.0`).

| Critério | Situação | Evidência ou lacuna |
| --- | --- | --- |
| Clonar e executar sem apoio oral | Atende | README e roteiro de retomada; na `v1.0.0` não subia no Python 3.9 do Mac. O teste de retomada rodou em um clone novo. Faltou a validação por outra equipe |
| Arquitetura e decisões documentadas | Atende | ADR-001 a ADR-003 e diagramas UML; na `v1.0.0` não tinha |
| Suíte automatizada verde | Atende | testes em banco de memória, verdes na `main`; na `v1.0.0` eram 3 testes no banco de desenvolvimento |
| Pipeline executado a cada push | Atende | GitHub Actions em todo push na `main` e em todo PR |
| Configuração separada do código | Parcial | variáveis no `.env`; ainda há chave padrão e senhas de demonstração no código |
| Release identificável e rastreável | Atende | tags `v1.0.0`, `v2.0.0-rc1` e `v2.0.0`, CHANGELOG e `/health` com a versão |
| Log e verificação de saúde | Parcial | `/health` confere o banco e erros vão para o log do terminal; o log não vai para arquivo |
| Plano de manutenção e handover | Atende | [roteiro de retomada](../07-sustentacao-e-encerramento/01-roteiro-de-retomada.md), guia de Git e defeitos restantes como issues |

- Risco de sustentação mais crítico: a configuração insegura por padrão. Quem publicar o sistema sem criar o `.env` roda com uma chave secreta conhecida, e a tela de login mostra as senhas de demonstração.
- Menor ação capaz de reduzir esse risco: fora do modo de demonstração, o sistema não sobe sem `SECRET_KEY` e esconde as senhas da tela de login. Está na issue #22, para a 2.1.
- Como a equipe vai provar a melhoria: com dois testes automáticos. Um sobe o sistema sem `SECRET_KEY` e espera uma mensagem de erro clara; o outro abre a tela de login e confere que não tem senha nela.
