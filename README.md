# case_tecnico

Título do Projeto:

🐾 Sistema CRUD de Gerenciamento de Pets – Teste Prático de Estágio

🎯# Objetivo do Sistema:

Este projeto tem como finalidade implementar um sistema CRUD completo (Create, Read, Update, Delete) para o gerenciamento de pets, conforme solicitado no teste prático de estágio.
A solução foi desenvolvida com foco em:

Simplicidade


Baixa dependência externa


Organização de código


Fácil manutenção


Portabilidade


Clareza na lógica


O sistema permite registrar, listar, editar, excluir e consultar informações de pets armazenados em um banco de dados local SQLite.


🐍 # Arquitetura da Solução

A aplicação foi desenvolvida utilizando Python como linguagem principal e SQLite como banco de dados local. A escolha por estas tecnologias foi feita com base em fatores como:

Python é simples, claro e amplamente utilizado para testes técnicos.

SQLite é um banco de dados que não requer instalação e funciona por arquivo local.

Ambas as tecnologias garantem rápida implementação, leveza e confiabilidade.

📌 # Tecnologias utilizadas
Linguagem:

Python 3 (nativo, sem dependências externas)

Bibliotecas nativas:

sqlite3 – manipulação do banco de dados

dataclasses – criação simples de classes de modelo

typing – tipagem estática opcional

datetime – validação e formatação de datas

os – verificação do caminho do arquivo do banco (opcional)

🧩 # Banco de Dados:

SQLite (petdb.sqlite)

Ferramentas opcionais utilizadas na validação:

DB Browser for SQLite (análise visual do banco)

Visual Studio Code (edição de código)

🗂 Estrutura do Banco de Dados
Tabela: pet

Campo | 	Tipo	 |  Descrição

id	| INTEGER	 | Chave primária autoincrementada

nome	| TEXT	| Nome do pet

especie	| TEXT  | 	Espécie do animal

idade	| INTEGER | Idade aproximada

data_entrada | TEXT  | 	Data de entrada (YYYY-MM-DD)

descricao | 	TEXT	| Descrição do pet

▶ Como Executar

1. Instale o Python 3.
2. Baixe/clonar este projeto.
3. Abra um terminal na pasta do projeto.
4. Execute:

📄 # Funcionalidades do Sistema
✔ 1. Cadastrar Pet (Create)

O usuário informa:

nome

espécie

idade

data de entrada

descrição

Após validações, o registro é inserido no banco usando SQL parametrizado.

✔ 2. Listar Pets (Read)

Mostra todos os registros cadastrados na tabela pet, convertidos em objetos da classe Pet, seguindo boa prática de modelo de domínio.

✔ 3. Buscar Pet por ID (Read)

Realiza uma consulta SQL filtrando pelo ID informado pelo usuário.
Retorna o pet correspondente ou indica caso não exista.

✔ 4. Atualizar Pet (Update)

O usuário informa o ID e os novos campos.
É realizada uma atualização no banco, validando se o registro existe.

✔ 5. Remover Pet (Delete)

Deleta um registro específico pelo ID.

✔ 6. Validações Implementadas

Nome não pode ser vazio

Espécie não pode ser vazia

Idade deve ser número inteiro

Data deve estar no formato correto (validação via datetime)

Descrição opcional

Identificador deve existir antes de atualizar/excluir

# Justificativa das escolhas técnicas
🔹 Python

Pelo fato de o candidato ainda estar aprendendo programação e banco de dados, Python se tornou a melhor escolha devido a:

- Sintaxe clara
  

- Comandos diretos
  

- Ampla documentação
  

- Sem necessidade de configuração complexa
  

🔹 SQLite

- Ideal para testes práticos:


- Não exige servidor


- Cria apenas um arquivo .sqlite


- Extremamente leve


- Suporta SQL real


- Funciona nativamente no Python


🔹 Dataclasses

Facilita a criação de objetos, diminui código e melhora a organização.

Pontos fortes do projeto

Código limpo e bem estruturado

Separação entre lógica, modelo e banco

Uso de SQL seguro com consultas parametrizadas

Fácil manutenção e escalabilidade

Extremamente portátil

Pode ser entregue para avaliação sem instalar nada extra

-> # Conclusão

O sistema CRUD desenvolvido cumpre 100% dos requisitos do teste prático.
Além de funcional, ele é organizado, seguro e escrito com boas práticas de desenvolvimento Python, garantindo facilidade de entendimento durante a avaliação.

📌 # Autor

Projeto desenvolvido por Eduardo Rodrigues para teste prático de estágio da DTI Digital.
