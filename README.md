SwagLabs E2E Tests
Este é um projeto de testes end-to-end (E2E) para o site Swag Labs, focado em validações de QA. O projeto contém testes automatizados para cenários de login, incluindo um teste de login bem-sucedido e outro com falha.
Objetivo
Automatizar a validação dos fluxos de login do Swag Labs, garantindo que o comportamento da funcionalidade está conforme esperado.
Tecnologias Utilizadas

Linguagem: Python
Framework de Teste: Playwright
Gerenciador de Dependências: pip
Controle de Versão: Git (hospedado no GitLab)

Pré-requisitos

Python 
Git instalado
Acesso ao repositório no GitLab
Navegador compatível (ex.: Chrome, Firefox)

Configuração do Projeto

Clone o repositório do GitLab:git clone <https://gitlab.com/lucasrof7/swaglabs_e2e_tests>


Acesse o diretório do projeto:cd swaglabs_e2e_tests


Instale as dependências: pip install -r requirements.txt;


Configure as variáveis de ambiente (se necessário):
Crie um arquivo .env com as credenciais de teste (ex.: usuário e senha).



Estrutura do Projeto
swaglabs_e2e_tests/
├── config/
│   ├── __init__.py 
│   ├── config.yaml 
├── pages/
│   ├── __init__.py 
│   ├── base_page.y
│   ├── login_page.y
├── reports/
│   ├── html/
│   ├── report.html
├── tests/
│   ├── __init__.py 
│   ├── test_login.py   # teste de login bem sucedido
│   ├── test_login02.py # teste de login com erro
├── utils/
│   ├── __init__.py 
│   ├── logger.py
├── pytest.ini  # Configurações do projeto (se usar pip) 
├── requirements.txt             
├── README.md                 # Este arquivo

Testes Incluídos
1. Teste de Login Bem-Sucedido

Descrição: Valida que um usuário com credenciais válidas consegue fazer login e acessar a página de produtos.
Cenário:
Acessa a página de login.
Insere um usuário e senha válidos (ex.: standard_user e secret_sauce).
Verifica se a página de produtos é exibida.


Arquivo: tests/test_login.py

2. Teste de Login com Falha

Descrição: Valida que um usuário com credenciais inválidas recebe uma mensagem de erro.
Cenário:
Acessa a página de login.
Insere um usuário ou senha inválidos (ex.: invalid_user e wrong_password).
Verifica se a mensagem de erro é exibida.


Arquivo: tests/test_login02.py

Como Executar os Testes

Certifique-se de que as dependências estão instaladas.
Execute os testes com o comando:npm run test  # ou outro comando, dependendo do framework


Para rodar um teste específico: python -m pytest tests/(nome do teste desejado.py)
Para rodar todos os teste: python -m pytest

Para abrir a interface gráfica do framework: playwright codegen "link do site"



Relatórios
Os resultados dos testes são gerados automaticamente e podem ser encontrados em:

[exemplo: reports/report.html]
Logs detalhados estão disponíveis no console durante a execução.
