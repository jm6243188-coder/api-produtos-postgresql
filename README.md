# API de Gerenciamento de Produtos — PostgreSQL

API REST desenvolvida em Python para gerenciamento de produtos, utilizando FastAPI e PostgreSQL.

## Tecnologias utilizadas

- Python
- FastAPI
- PostgreSQL
- Psycopg 3
- Pydantic
- Python-dotenv
- Uvicorn

## Funcionalidades

- Cadastro de produtos.
- Listagem de todos os produtos.
- Filtragem por produtos ativos e inativos.
- Consulta de produtos por ID.
- Atualização de produtos.
- Alteração de status.
- Exclusão de produtos.
- Criação automática do banco de dados e da tabela.
- Utilização de variáveis de ambiente.
- Tratamento de erros e transações.

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| POST | /produtos | Cadastrar produto |
| GET | /produtos | Listar produtos |
| GET | /produtos/{id} | Buscar produto |
| PUT | /produtos/{id} | Atualizar produto |
| PATCH | /produtos/{id} | Alterar status |
| DELETE | /produtos/{id} | Excluir produto |

## Como executar o projeto

1. Tenha o Python e o PostgreSQL instalados.
2. Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

3. Crie um arquivo `.env` seguindo o modelo `.env.example` e informe a senha do PostgreSQL.

4. Crie o banco de dados e a tabela:

```bash
python banco.py
```

5. Execute a aplicação:

```bash
python -m uvicorn main:app --reload
```

6. Acesse a documentação interativa:

http://127.0.0.1:8000/docs

## Objetivo do projeto

Consolidar conhecimentos em desenvolvimento backend, construção de APIs REST, modularização, integração com PostgreSQL, consultas SQL e segurança de credenciais utilizando variáveis de ambiente.