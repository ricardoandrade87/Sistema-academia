# STYLLU ACADEMIA --- Sistema de Gerenciamento de Fichas de Treino

## 1. Sobre o Projeto

O projeto **STYLLU ACADEMIA** consiste no desenvolvimento de um sistema
web para auxiliar no gerenciamento de alunos e na criação de fichas de
treino em uma academia.

A plataforma foi desenvolvida com o propósito de substituir processos
manuais por uma solução digital, permitindo que o professor organize
informações dos alunos e gerencie suas fichas de treinamento de maneira
mais prática.

O sistema possui uma interface voltada ao professor, com funcionalidades
de cadastro, consulta e gerenciamento de alunos, além da criação,
edição, visualização e impressão de fichas de treino.

### Definição do Problema

A criação e a organização das fichas de treino podem ser realizadas
manualmente, utilizando papel e caneta. Esse processo pode dificultar a
organização das informações, a atualização dos exercícios e a consulta
dos registros dos alunos.

Diante desse cenário, surgiu a proposta de desenvolver uma plataforma
que auxilie a academia na organização dessas atividades, utilizando
recursos tecnológicos para tornar o gerenciamento mais eficiente.

## 2. Objetivos do Projeto

### Objetivo Geral

Desenvolver um sistema web para facilitar o gerenciamento de alunos e a
criação de fichas de treino, oferecendo ao professor uma ferramenta
digital para organizar e administrar as atividades da academia.

### Objetivos Específicos

-   Desenvolver uma interface simples e intuitiva.
-   Permitir o cadastro e a autenticação de professores.
-   Possibilitar o cadastro e a consulta de alunos.
-   Organizar as fichas de treino individualmente por aluno.
-   Permitir a criação, edição e exclusão de fichas.
-   Disponibilizar a impressão das fichas de treino.
-   Utilizar um banco de dados para armazenar e organizar as
    informações.
-   Integrar a interface com o servidor por meio de uma API.

## 3. Tecnologias Utilizadas

### Front-end

Responsável pela estrutura visual e pela interação do usuário com o
sistema.

-   **HTML5:** estruturação das páginas.
-   **CSS3:** estilização e organização dos elementos da interface.
-   **JavaScript:** funcionalidades interativas, validações e
    comunicação com o backend.

### Back-end

Responsável pelo processamento das informações, gerenciamento das
requisições e comunicação com o banco de dados.

-   **Python:** linguagem utilizada no desenvolvimento do servidor.
-   **Flask:** framework utilizado para a criação da aplicação e
    disponibilização das rotas da API.
-   **Flask-CORS:** utilizado para permitir requisições entre diferentes
    origens.

### Banco de Dados

-   **SQLite:** banco de dados utilizado para armazenar as informações
    do sistema.
-   **SQL:** linguagem utilizada para criação, consulta e manipulação
    dos dados.

O banco de dados possui cinco tabelas principais:

  -----------------------------------------------------------------------
  Tabela                              Finalidade
  ----------------------------------- -----------------------------------
  `professores`                       Armazena os dados de autenticação
                                      dos professores.

  `alunos`                            Armazena as informações dos alunos
                                      cadastrados.

  `exercicios`                        Armazena os exercícios disponíveis.

  `fichas_treino`                     Armazena as fichas vinculadas aos
                                      alunos.

  `ficha_exercicios`                  Relaciona os exercícios às fichas e
                                      registra séries, repetições, carga,
                                      descanso e ordem.
  -----------------------------------------------------------------------

## 4. Ferramentas Utilizadas

Durante o desenvolvimento do projeto, foram utilizadas ferramentas para
programação, organização dos arquivos e gerenciamento do código.

-   **Visual Studio Code:** editor de código utilizado no
    desenvolvimento.
-   **Git:** ferramenta de controle de versão.
-   **GitHub:** plataforma utilizada para hospedagem do repositório e
    organização do código entre os integrantes.
-   **DB Browser for SQLite:** ferramenta utilizada para visualizar e
    gerenciar o banco de dados SQLite.

### Estrutura do Projeto

O projeto está organizado em diretórios que separam as responsabilidades
do sistema:

``` text
Sistema-academia/
├── backend/
│   ├── config/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── app.py
│   └── requirements.txt
├── database/
│   ├── schema.sql
│   └── academia.db
├── docs/
├── firebase/
├── frontend/
│   ├── css/
│   ├── js/
│   └── páginas/
│       ├── home.html
│       ├── login.html
│       ├── cadastro_user.html
│       ├── alunos.html
│       ├── fichas_aluno.html
│       └── ficha_semanal.html
└── .gitignore
```

### Instalação e Execução

Para executar o sistema localmente, é necessário ter instalado:

-   Python.
-   Git.
-   Visual Studio Code (recomendado).

**1. Clonar o repositório**

Abra o terminal e execute:

``` bash
git clone https://github.com/ricardoandrade87/Sistema-academia.git
```

**2. Acessar a pasta do projeto**

``` bash
cd Sistema-academia
```

**3. Acessar a pasta do backend**

``` bash
cd backend
```

**4. Instalar as dependências**

``` bash
pip install -r requirements.txt
```

**5. Iniciar o servidor Flask**

``` bash
python app.py
```

O servidor será iniciado na porta 5000.

**6. Verificar o funcionamento**

Acesse o endereço abaixo no navegador:

``` text
http://localhost:5000/health
```

Essa rota verifica o funcionamento da aplicação e a conexão com o banco
de dados, retornando o status do servidor e as tabelas encontradas.

**Observação:** a execução do servidor Flask, por si só, não comprova
que as páginas HTML serão servidas por ele. A interface frontend e o
backend precisam estar configurados para se comunicar corretamente.

### Configuração do Banco de Dados

O sistema utiliza SQLite e realiza a inicialização do banco de dados por
meio do arquivo `schema.sql`.

A aplicação cria automaticamente o diretório do banco de dados quando
necessário e utiliza, por padrão, o arquivo:

``` text
database/academia.db
```

Também existe a possibilidade de definir outro caminho para o banco de
dados por meio da variável de ambiente `DATABASE_PATH`.

### API do Sistema

A comunicação entre o front-end e o back-end ocorre por meio de uma API
desenvolvida com Flask, utilizando requisições HTTP e dados no formato
JSON.

As principais rotas estão organizadas nos seguintes grupos:

  -----------------------------------------------------------------------------------------------
  Grupo                   Endpoint                                        Métodos HTTP
  ----------------------- ----------------------------------------------- -----------------------
  Autenticação            `/api/auth/register`                            POST

  Autenticação            `/api/auth/login`                               POST

  Alunos                  `/api/alunos`                                   GET, POST

  Alunos                  `/api/alunos/<id>`                              GET, PATCH, DELETE

  Exercícios              `/api/exercicios`                               GET, POST

  Exercícios              `/api/exercicios/<id>`                          GET, DELETE

  Fichas                  `/api/fichas`                                   GET, POST

  Fichas                  `/api/fichas/<id>`                              GET, PUT, DELETE

  Fichas                  `/api/fichas/aluno/<aluno_id>`                  GET

  Exercícios da ficha     `/api/fichas/<ficha_id>/exercicios`             GET, POST

  Exercícios da ficha     `/api/fichas/exercicios/<ficha_exercicio_id>`   DELETE

  Professores             `/api/professores`                              GET, POST

  Professores             `/api/professores/<id>`                         GET
  -----------------------------------------------------------------------------------------------

Além dessas rotas, existe o endpoint `/health`, utilizado para verificar
o funcionamento do servidor e a inicialização do banco de dados.

## 5. Interface do Sistema

A interface foi desenvolvida com foco na facilidade de utilização e na
organização das informações. O sistema possui menu lateral para
navegação entre as principais áreas e oferece suporte aos temas claro e
escuro.

### Login e Cadastro de Professor

A área de autenticação permite que o professor realize seu cadastro
utilizando e-mail e senha.

O sistema também disponibiliza uma página de login para autenticação.
Durante o cadastro, são realizadas validações para verificar o
preenchimento dos campos, a confirmação da senha e o comprimento mínimo
de seis caracteres.

### Página Inicial

A página inicial apresenta a área de gerenciamento do professor,
disponibilizando acesso às principais funcionalidades do sistema, como a
área de alunos e o gerenciamento de fichas.

Também apresenta uma área destinada à visualização das fichas recentes.

### Cadastro e Gerenciamento de Alunos

A página de alunos permite cadastrar e consultar os registros
existentes.

Entre as informações utilizadas no formulário de cadastro estão:

-   Nome.
-   Data de nascimento.
-   Altura.
-   Peso.

A página também possui campo de pesquisa por nome, exibição dos alunos
cadastrados e opção de exclusão de registros.

### Gerenciamento de Fichas

A página geral de fichas apresenta os alunos cadastrados e a quantidade
de fichas vinculadas a cada um.

O professor pode pesquisar alunos pelo nome e acessar a área individual
de gerenciamento de fichas.

### Fichas Individuais

Cada aluno possui uma área específica para gerenciamento de suas fichas
de treino.

Nessa página, o professor pode:

-   Criar uma nova ficha.
-   Definir o nome da ficha.
-   Selecionar o dia da semana.
-   Informar o conteúdo do treino.
-   Adicionar observações.
-   Visualizar as fichas cadastradas.
-   Editar o conteúdo de uma ficha.
-   Excluir fichas mediante confirmação.
-   Imprimir as fichas de treino.

A impressão gera um documento organizado com a identificação da
academia, nome do aluno, nome da ficha, dia da semana, conteúdo do
treino e espaço para assinatura do professor.

### Recursos Visuais

O sistema também apresenta recursos para melhorar a experiência de
utilização:

-   Menu lateral de navegação.
-   Ícones para identificação das funcionalidades.
-   Alternância entre tema claro e escuro.
-   Mensagens informativas para situações de sucesso e erro.
-   Campos de pesquisa para facilitar a localização de registros.

### Testes de Usabilidade

A interface foi estruturada considerando a facilidade de navegação e a
organização das funcionalidades.

O sistema possui mensagens para situações como ausência de registros,
erros de comunicação com o servidor e confirmação de operações.

**Observação:** os resultados de testes formais com usuários não foram
especificados nesta documentação.

## 6. Considerações Finais

O desenvolvimento do sistema STYLLU ACADEMIA representa uma proposta de
aplicação da tecnologia para solucionar uma necessidade identificada no
ambiente de uma academia.

A plataforma reúne funcionalidades de cadastro e gerenciamento de
alunos, autenticação de professores e organização de fichas de treino em
um único sistema.

A utilização de tecnologias como HTML, CSS, JavaScript, Python, Flask e
SQLite possibilitou a construção de uma aplicação que integra interface,
processamento de dados e armazenamento de informações.

Além de contribuir para a organização das atividades da academia, o
projeto proporcionou aos integrantes a oportunidade de aplicar
conhecimentos adquiridos durante o curso de Sistemas de Informação,
envolvendo desenvolvimento web, banco de dados, programação e trabalho
em equipe.

### Colaboradores

-   **Arthur Felipe Castro Barbosa** --- 01886375
-   **Carlos Eduardo Holanda Soares** --- 01895375
-   **Ricardo Araújo Milanez de Sena Andrade** --- 01901307
-   **Samuel Lucas Lima de Souza** --- 01914652

**Orientador:** Prof. Filipe Araújo

**Data:** Dezembro de 2026
