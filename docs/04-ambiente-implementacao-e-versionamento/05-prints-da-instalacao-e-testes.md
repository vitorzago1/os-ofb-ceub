# Prints da instalação e dos testes

Para mostrar que o sistema sobe do zero seguindo só o README, os passos foram feitos numa cópia nova do repositório, baixada do GitHub, com um ambiente virtual novo. A pedido do Gabriel, os comandos rodaram no Terminal do Mac do Vitor, em 06/12/2026, e os prints abaixo são dessa execução. É a mesma máquina do projeto, mas numa pasta nova.

## 1. Clone e ambiente virtual

O `git clone` baixa a versão que está na `main`, que tem como último merge o PR #44. Depois a gente cria a `.venv` com o Python 3.12 e confere a versão.

![Clone do repositório e criação do ambiente virtual com o Python 3.12](prints/01-clone-e-ambiente-virtual.png)

## 2. Instalação das dependências

O `pip install -r requirements.txt` instala as versões fixas do arquivo. O print mostra o fim da instalação, com a lista do que foi instalado.

![Fim da instalação das dependências do requirements.txt](prints/02-instalacao-das-dependencias.png)

## 3. Sistema no ar

Depois de copiar o `.env.example` para `.env`, o `python app.py` cria o banco com os dados de demonstração e sobe o sistema em `http://127.0.0.1:5000`. A última linha é a tela de login respondendo com o código 200. O aviso em vermelho é padrão do Flask e só lembra que esse servidor é para desenvolvimento.

![Sistema rodando em http://127.0.0.1:5000](prints/03-sistema-no-ar.png)

## 4. Testes automáticos e cobertura

Com as dependências de desenvolvimento instaladas, o `pytest --cov` rodou os 95 testes. Todos passaram, e a cobertura total ficou em 93%. Os mesmos testes rodam no GitHub Actions a cada pull request, como está no [pipeline](../05-qualidade-e-testes/03-pipeline.md).

![Resultado do pytest com a cobertura de cada arquivo](prints/04-testes-e-cobertura.png)
