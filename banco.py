import psycopg
import os
from dotenv import load_dotenv

load_dotenv()

def criar_banco():
    conexao = psycopg.connect(
        host="localhost",
        port=5432,
        dbname="postgres",
        user="postgres",
        password=os.getenv("DB_PASSWORD"),
        autocommit=True
    )

    cursor = conexao.cursor()

    cursor.execute(
        "SELECT datname FROM pg_database WHERE datname = %s",
        ("banco_produtos",)
    )

    banco_encontrado = cursor.fetchone()
    if banco_encontrado is None:
        cursor.execute("CREATE DATABASE banco_produtos")

    conexao.close()


def conectar_banco():

    return psycopg.connect(
        host="localhost",
        port=5432,
        dbname="banco_produtos",
        user="postgres",
        password=os.getenv("DB_PASSWORD")
    )

def criar_tabela_produtos():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome TEXT,
    preco NUMERIC(10,2),
    estoque INTEGER,
    ativo BOOLEAN
    )
    """)

    conexao.commit()
    conexao.close()

criar_banco()
criar_tabela_produtos()