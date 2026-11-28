import psycopg
from fastapi import APIRouter, HTTPException, Path
from banco import conectar_banco
from schemas.produtos import EntradaCriarProduto, SaidaCriarProduto, SaidaListarProdutos, AtualizarProduto, SaidaAtualizarProduto, SaidaAtualizarAtivo, EntradaAtualizarAtivo, SaidaDeletarProduto

router = APIRouter(prefix="/produtos")

@router.post("", response_model=SaidaCriarProduto)
def criar_produto(entrada: EntradaCriarProduto):
    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT * FROM produtos WHERE nome = %s",
            (entrada.nome,)
        )

        produto_encontrado = cursor.fetchone()
        if produto_encontrado is not None:
            raise HTTPException(
                status_code=409,
                detail="Ja existe um produto com este nome"
            )

        if entrada.preco <= 0:
            raise HTTPException(
                status_code=400,
                detail="O preço precisa ser maior que zero"
            )

        if entrada.estoque < 0:
            raise HTTPException(
                status_code=400,
                detail="O estoque precisa ser zero ou maior que zero"
            )

        cursor.execute("""
        INSERT INTO produtos (nome, preco, estoque, ativo)
        VALUES (%s, %s, %s, %s)
        RETURNING id
        """, (entrada.nome, entrada.preco, entrada.estoque, True)
        )

        produto_id = cursor.fetchone()[0]

        conexao.commit()

        return {
            "mensagem": "Produto criado com sucesso",
            "id": produto_id,
            "nome": entrada.nome,
            "preco": entrada.preco,
            "estoque": entrada.estoque,
            "ativo": True
        }

    except psycopg.Error as erro:
        conexao.rollback()

        print(f"Erro no criar produto: {erro}")

        raise HTTPException(
            status_code=500,
            detail="Erro interno no PostgreSQL"
        )

    finally:
        conexao.close()

@router.get("", response_model=list[SaidaListarProdutos])
def listar_produtos(ativo: bool | None = None):
    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()

        if ativo is not None:
            cursor.execute(
                "SELECT * FROM produtos WHERE ativo = %s",
                (ativo,)
            )

        else:
            cursor.execute("SELECT * FROM produtos")

        produtos_encontrados = cursor.fetchall()
        if produtos_encontrados == []:
            return []

        resultado = []

        for produto in produtos_encontrados:
            resultado.append({
                "id": produto[0],
                "nome": produto[1],
                "preco": produto[2],
                "estoque": produto[3],
                "ativo": produto[4]
            })

        return resultado

    except psycopg.Error as erro:
        print(f"Erro no listar produtos: {erro}")

        raise HTTPException(
            status_code=500,
            detail="Erro interno no PostgreSQL"
        )

    finally:
        conexao.close()

@router.get("/{id}", response_model=SaidaListarProdutos)
def listar_produto_especifico(id: int = Path(gt=0)):
    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT * FROM produtos WHERE id = %s",
            (id,)
        )

        produto_encontrado = cursor.fetchone()
        if produto_encontrado is None:
            raise HTTPException(
                status_code=404,
                detail="Nenhum produto encontrado"
            )

        return {
            "id": produto_encontrado[0],
            "nome": produto_encontrado[1],
            "preco": produto_encontrado[2],
            "estoque": produto_encontrado[3],
            "ativo": produto_encontrado[4]
        }

    except psycopg.Error as erro:
        print(f"Erro no listar produto especifico: {erro}")

        raise HTTPException(
            status_code=500,
            detail="Erro interno no PostgreSQL"
        )

    finally:
        conexao.close()

@router.put("/{id}", response_model=SaidaAtualizarProduto)
def atualizar_produto_especifico(entrada: AtualizarProduto, id: int = Path(gt=0)):
    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT * FROM produtos WHERE id = %s",
            (id,)
        )

        produto_encontrado = cursor.fetchone()
        if produto_encontrado is None:
            raise HTTPException(
                status_code=404,
                detail="Nenhum produto encontrado"
            )

        cursor.execute(
            "SELECT * FROM produtos WHERE nome = %s AND id != %s",
            (entrada.nome, id)
        )

        produto2_encontrado = cursor.fetchone()
        if produto2_encontrado is not None:
            raise HTTPException(
                status_code=409,
                detail="Ja existe outro produto com este mesmo nome"
            )

        if entrada.preco <= 0:
            raise HTTPException(
                status_code=400,
                detail="O preço precisa ser maior que zero"
            )

        if entrada.estoque < 0:
            raise HTTPException(
                status_code=400,
                detail="O estoque deve ser zero ou maior"
            )

        cursor.execute("""
        UPDATE produtos
        SET nome = %s, preco = %s, estoque = %s, ativo = %s
        WHERE id = %s
        """, (entrada.nome, entrada.preco, entrada.estoque, entrada.ativo, id)
        )

        conexao.commit()

        return {
            "mensagem": "Produto atualizado com sucesso",
            "id": produto_encontrado[0],
            "nome": entrada.nome,
            "preco": entrada.preco,
            "estoque": entrada.estoque,
            "ativo": entrada.ativo
        }

    except psycopg.Error as erro:
        conexao.rollback()

        print(f"Erro no atualizar produto especifico: {erro}")

        raise HTTPException(
            status_code=500,
            detail="Erro interno no PostgreSQL"
        )

    finally:
        conexao.close()


@router.patch("/{id}", response_model=SaidaAtualizarAtivo)
def atualizar_ativo(entrada: EntradaAtualizarAtivo, id: int = Path(gt=0)):
    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT * FROM produtos WHERE id = %s",
            (id,)
        )

        produto_encontrado = cursor.fetchone()
        if produto_encontrado is None:
            raise HTTPException(
                status_code=404,
                detail="Nenhum produto encontrado"
            )

        cursor.execute("""
        UPDATE produtos
        SET ativo = %s WHERE id = %s
        """, (entrada.ativo, id)
        )

        conexao.commit()

        return {
            "mensagem": "Produto atualizado com sucesso",
            "ativo": entrada.ativo
        }

    except psycopg.Error as erro:
        conexao.rollback()

        print(f"Erro no atualizar ativo: {erro}")

        raise HTTPException(
            status_code=500,
            detail="Erro interno no PostgreSQL"
        )

    finally:
        conexao.close()


@router.delete("/{id}", response_model=SaidaDeletarProduto)
def deletar_produto(id: int = Path(gt=0)):
    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT * FROM produtos WHERE id = %s",
            (id,)
        )

        produto_encontrado = cursor.fetchone()
        if produto_encontrado is None:
            raise HTTPException(
                status_code=404,
                detail="Nenhum produto encontrado"
            )

        cursor.execute("DELETE FROM produtos WHERE id = %s",
                       (id,))

        conexao.commit()

        return {
            "mensagem": "Produto deletado com sucesso",
            "id": id,
            "nome": produto_encontrado[1]
        }

    except psycopg.Error as erro:
        conexao.rollback()

        print(f"Erro no deletar produto: {erro}")

        raise HTTPException(
            status_code=500,
            detail="Erro interno no PostgreSQL"
        )

    finally:
        conexao.close()