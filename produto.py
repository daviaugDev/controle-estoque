
import sqlite3
import math


def cadastrar_produto():
    codigo = input("Código do produto = ").strip()
    nome = input("Nome do produto = ").strip()
    descricao = input("Descrição do produto = ").strip()

    if not codigo or not nome:
        print("Erro: código e nome são obrigatórios!")
        return

    try:
        preco = float(input("Preço do produto = ").replace(",", "."))
        quantidade = int(input("Quantidade em estoque = "))
    except ValueError:
        print("Erro: informe valores numéricos válidos!")
        return

    if not math.isfinite(preco) or preco <= 0:
        print("Erro: o preço deve ser positivo e válido!")
        return

    if quantidade < 0:
        print("Erro: a quantidade não pode ser negativa!")
        return

    conexao = sqlite3.connect("estoque.db")
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT id_produto FROM produto WHERE codigo = ?",
        (codigo,)
    )

    if cursor.fetchone():
        print("Erro: código de produto já cadastrado!")
        conexao.close()
        return

    cursor.execute("""
        INSERT INTO produto (
            codigo,
            nome,
            descricao,
            preco,
            quantidade_estoque
        )
        VALUES (?, ?, ?, ?, ?)
    """, (codigo, nome, descricao, preco, quantidade))

    conexao.commit()
    conexao.close()

    print("Produto cadastrado com sucesso!")


def excluir_produto():
    try:
        id_produto = int(input("Qual o id do produto = "))
    except ValueError:
        print("Erro: informe um ID válido!")
        return

    conexao = sqlite3.connect("estoque.db")
    cursor = conexao.cursor()

    cursor.execute("""
        DELETE FROM produto
        WHERE id_produto = ?
    """, (id_produto,))

    if cursor.rowcount == 0:
        print("Erro: produto não encontrado!")
    else:
        conexao.commit()
        print("Produto excluído com sucesso!")

    conexao.close()


def listar_produto():
    conexao = sqlite3.connect("estoque.db")
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM produto")
    produtos = cursor.fetchall()

    if not produtos:
        print("Nenhum produto cadastrado no estoque")

    for produto in produtos:
        print(produto)

    conexao.close()


# excluir_produto()
# listar_produto()
# cadastrar_produto()
